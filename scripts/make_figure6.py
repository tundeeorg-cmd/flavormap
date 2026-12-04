"""Figure 6: unit × ingredient TF-IDF heatmap by register (TIMELINE T1.20).

    uv run python -m scripts.make_figure6 [--unit region|province] [--threshold N]
                                          [--out figures/fig6_heatmap.png]

**Unit.** Default region, RQ1's analysis unit (HD-37 C); ``--unit province`` draws the
original province figure. At region level no commercial count threshold has been decided
(HD-23's applies to provinces), so the default there is 0: every region is drawn and each
panel title carries its recipe count. Pass ``--threshold`` to apply one.

Reads the Parquet that `make parquet` writes; `make figures` runs this. The design is
documented in `src/viz/figure6.py`.

**Which provinces appear.** HD-23: the count threshold applies to the commercial register
only. A commercial province enters with at least ``--threshold`` recipes in
``v_recipes_clean``. Official and domestic provinces always enter. The default threshold
is ``PROVINCE_MIN_N`` (10, HD-24), the lowest headline value; 15 and 25 are the others
(CLAUDE.md §7.5). The filter runs **before** TF-IDF, so a province not shown does not
shape the weights of those that are.

**Caption data block** (counts only, for the paper's caption and numbers.md): a
``.json`` beside the PNG with the unit, weighting, threshold, lexicon mode, ingredients
shown, recipes per unit per register, and ``caption_note`` (the same counts as one
sentence for the paper's caption; the figure itself carries no footer). No ingredient
names.

Labels: provinces by English name; ingredients by the lexicon's English gloss where one
exists, else the Thai name. At region level (the paper's Figure 1, layout 2026-11-22)
ingredients are rows labelled Thai name + gloss, the top ``REGION_TOP_N`` (25) by
variance, and ``fig6_values.csv`` beside the PNG
holds every drawn cell's TF-IDF value for prose to cite.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

from src.analyze.eligibility import caption
from src.analyze.rq1_registers import (
    ANALYSIS_UNIT,
    COLUMN,
    PROCESSED,
    UNITS,
    InputError,
    load_inputs,
    profiles,
)
from src.config import FIGURES_DIR, PROVINCE_MIN_N
from src.viz.figure6 import TOP_N, Heatmap, build, drawn_registers, render, render_paired

OUT = FIGURES_DIR / "fig6_heatmap.png"
# Researcher, 2026-11-23: the paper's Figure 1 (region level) shows the top 25 ingredients
# by variance; the province figure keeps TOP_N.
REGION_TOP_N = 25


def commercial_filter(data: pd.DataFrame, threshold: int,
                      column: str = "province_code") -> pd.DataFrame:
    """Drop commercial recipes in units below `threshold` (HD-23 for provinces). Other
    registers pass untouched."""
    commercial = data["register"] == "commercial"
    counts = data[commercial].groupby(column)["recipe_id"].nunique()
    keep = set(counts[counts >= threshold].index)
    return data[~commercial | data[column].isin(keep)]


def labels(processed: Path = PROCESSED) -> tuple[dict[str, str], dict[str, str]]:
    provinces = pd.read_parquet(processed / "provinces.parquet")
    lexicon = pd.read_parquet(processed / "canonical_ingredients.parquet")
    province_label = dict(zip(provinces["province_code"], provinces["name_en"], strict=True))
    ingredient_label = {
        cid: (en if isinstance(en, str) and en else th)
        for cid, en, th in zip(lexicon["canonical_id"], lexicon["name_en"],
                               lexicon["name_th"], strict=True)
    }
    return province_label, ingredient_label


# HD-6 (b), researcher, 2026-11-22: English display labels in the paper figure only. The
# lexicon's name_en is untouched and is corrected after submission, before the January
# 2027 release. Data, ids and mappings are unaffected.
LABEL_OVERRIDE = {"ING_0029": "Coriander (cilantro)",
                  "ING_0050": "Culantro (sawtooth coriander)"}


def display_gloss(canonical_id: str, name_en: object) -> str:
    """HD-6 (b) display rules: the two named overrides, every "chili" spelt "chilli",
    first letter capitalised. Applied to figure labels, never written back."""
    gloss = LABEL_OVERRIDE.get(canonical_id,
                               name_en.strip() if isinstance(name_en, str) else "")
    gloss = re.sub(r"\bchili\b", "chilli", gloss, flags=re.I)
    return gloss[:1].upper() + gloss[1:]


def thai_gloss_labels(processed: Path = PROCESSED) -> dict[str, str]:
    """Row labels for the paper figure: Thai name, then the English gloss in brackets
    (after `display_gloss`). A gloss that carries its own bracket keeps it as a comma
    ("Young green chilli, prik num") so brackets never nest."""
    lexicon = pd.read_parquet(processed / "canonical_ingredients.parquet")
    out = {}
    for cid, en, th in zip(lexicon["canonical_id"], lexicon["name_en"], lexicon["name_th"],
                           strict=True):
        gloss = display_gloss(cid, en)
        gloss = gloss.replace(" (", ", ").replace(")", "")
        out[cid] = f"{th} ({gloss})" if gloss else th
    return out


def write_values(heatmap: Heatmap, path: Path, processed: Path = PROCESSED) -> Path:
    """Every drawn cell as one row (ingredient, register, unit, TF-IDF), rows in the
    figure's order, so prose about Figure 1 can cite exact values."""
    lexicon = pd.read_parquet(processed / "canonical_ingredients.parquet").set_index(
        "canonical_id")
    rows = []
    for register in drawn_registers(heatmap):
        for i, unit in enumerate(heatmap.provinces):
            for j, cid in enumerate(heatmap.ingredients):
                v = heatmap.values[register][i, j]
                rows.append({"figure_row": j + 1, "canonical_id": cid,
                             "name_th": lexicon.at[cid, "name_th"],
                             "name_en": lexicon.at[cid, "name_en"], "register": register,
                             "unit": unit,
                             "tfidf": None if np.isnan(v) else round(float(v), 6)})
    pd.DataFrame(rows).to_csv(path, index=False, encoding="utf-8")
    return path


def caption_block(counts: dict[str, pd.Series], unit: str, threshold: int,
                  n_ingredients: int, top_n: int, reviewed_only: bool) -> dict[str, object]:
    """Figure 6's caption numbers, counts only."""
    per = {r: {str(u): int(n) for u, n in c.items()} for r, c in counts.items()}
    return {
        "figure": "fig6_heatmap", "unit": unit, "weighting": "tfidf",
        "commercial_threshold": threshold, "top_n_requested": top_n,
        "ingredients_shown": n_ingredients,
        "lexicon": "reviewed-only" if reviewed_only else "all entries",
        "recipes_per_unit": per,
        "recipes_total": {r: sum(v.values()) for r, v in per.items()},
        "units_per_register": {r: len(v) for r, v in per.items()},
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--unit", choices=UNITS, default=ANALYSIS_UNIT)
    ap.add_argument("--threshold", type=int, default=None,
                    help=f"commercial minimum per unit (default: province {PROVINCE_MIN_N}, "
                         "region 0)")
    ap.add_argument("--top-n", type=int, default=None,
                    help=f"ingredients by variance (default: region {REGION_TOP_N}, "
                         f"province {TOP_N})")
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--processed", type=Path, default=PROCESSED)
    ap.add_argument("--reviewed-only", action="store_true",
                    help="use only entries drafted or reviewed by the researcher")
    args = ap.parse_args(argv)
    if args.reviewed_only and args.out == OUT:
        args.out = OUT.with_name(OUT.stem + "_reviewed" + OUT.suffix)
    try:
        data = load_inputs(args.processed, reviewed_only=args.reviewed_only)
    except InputError as e:
        raise SystemExit(f"{e}") from None
    unit, column = args.unit, COLUMN[args.unit]
    threshold = args.threshold if args.threshold is not None else (
        PROVINCE_MIN_N if unit == "province" else 0)
    if args.top_n is None:
        args.top_n = REGION_TOP_N if unit == "region" else TOP_N
    data = commercial_filter(data, threshold, column)
    heatmap = build(profiles(data, unit, "tfidf"), top_n=args.top_n)
    counts = {r: data[data["register"] == r].dropna(subset=[column])
              .groupby(column)["recipe_id"].nunique()
              for r in ("official", "commercial", "domestic")}
    if unit == "province":
        text = (f"Official: {len(counts['official'])} of 77 provinces. "
                f"Commercial, at ≥ {threshold} recipes (HD-23): "
                f"{caption(counts['commercial'].to_dict(), threshold)}. "
                f"Domestic: {len(counts['domestic'])} of 77 provinces. ")
    else:
        text = "Recipes per region — " + "; ".join(
            f"{r}: " + (", ".join(f"{u} {n}" for u, n in counts[r].items()) or "none")
            for r in ("official", "commercial", "domestic")) + ". "
        if threshold:
            text += f"Commercial regions with < {threshold} recipes dropped. "
    text += f"Top {len(heatmap.ingredients)} ingredients by variance."
    if args.reviewed_only:
        text += " Reviewed lexicon entries only."
    province_label, ingredient_label = labels(args.processed)
    if unit == "region":
        render_paired(heatmap, args.out, row_label=thai_gloss_labels(args.processed))
        write_values(heatmap, args.out.with_name(args.out.stem.replace("_heatmap", "")
                                                 + "_values.csv"), args.processed)
    else:
        render(heatmap, args.out, province_label=province_label,
               ingredient_label=ingredient_label, unit_name=unit)
    block = caption_block(counts, unit, threshold, len(heatmap.ingredients), args.top_n,
                          args.reviewed_only)
    block["caption_note"] = text  # counts for the paper's caption; not drawn on the figure
    args.out.with_suffix(".json").write_text(json.dumps(block, indent=1, ensure_ascii=False),
                                             encoding="utf-8")
    print(f"wrote {args.out} ({len(heatmap.provinces)} {unit}s × "
          f"{len(heatmap.ingredients)} ingredients)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
