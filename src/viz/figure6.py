"""Figure 6: province × ingredient heatmap, faceted by register (TIMELINE T1.20).

**Unit.** Built for provinces; since HD-37 (C, 2026-11-06) RQ1 runs at region level, so
the same layout also draws region × ingredient (``unit_name="region"``): the "province"
fields below then hold region names.

Specified in Bible v4 §12 and CLAUDE.md §6: fill = TF-IDF, the top ~60 ingredients by
variance, **both axes seriated by clustering, never alphabetical**, one panel per
register. 2D (rule 10), 300 dpi, one sequential hue.

**Layout (2026-11-13, researcher).** Panels stacked vertically, official on top; a
register with no recipes gets no panel (domestic, until interviews exist); ingredient
labels on the bottom panel only; portrait at A4 text width; recipe counts per unit in the
caption, not drawn on the figure.

How the specification is met, so each step can be checked or changed:

- **TF-IDF** is `src.analyze.rq1_registers`'s ``tfidf`` weighting: the share of a
  province's recipes containing an ingredient, times a smoothed inverse document frequency
  over every (register, province) vector. Figure and RQ1 use one definition.
- **Ingredients** are the `top_n` with the highest variance across every (register,
  province) row, with an absent ingredient counted as 0.
- **Seriation** is average-linkage hierarchical clustering on cosine distance, with
  optimal leaf ordering (`scipy.cluster.hierarchy`), so neighbouring rows and columns are
  the most similar ones. Provinces are clustered on their three register blocks side by
  side, so **one province order serves every panel**, and ingredients on every row
  pooled, so **one ingredient order serves all three**. All-zero rows go last.
- **No data is not zero.** A province with no recipes from a register is a hatched grey
  row in that register's panel. A pale cell means the province has recipes but the
  ingredient is absent from them.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")  # no display needed to write a PNG
import matplotlib.pyplot as plt  # noqa: E402  - must follow the backend selection
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.patches import Patch, Rectangle  # noqa: E402
from scipy.cluster.hierarchy import leaves_list, linkage, optimal_leaf_ordering  # noqa: E402
from scipy.spatial.distance import pdist  # noqa: E402

from src.analyze.rq1_registers import Profile  # noqa: E402
from src.viz.thai_font import font_family  # noqa: E402

REGISTERS: tuple[str, ...] = ("official", "commercial", "domestic")
TOP_N = 60

SURFACE = "#ffffff"
RULE = "#3a403c"
TITLE_INK = "#16191a"
NO_DATA_FILL = "#f0efec"
NO_DATA_INK = "#8a8e8b"
# One hue, light to dark (sequential). Light end is off-white, so "absent" reads as
# empty paper rather than as a colour.
CMAP = LinearSegmentedColormap.from_list(
    "fig6", ["#f7fbff", "#c6dbef", "#6baed6", "#2171b5", "#08306b"]
)


@dataclass(frozen=True)
class Heatmap:
    provinces: list[str]          # province codes, seriated
    ingredients: list[str]        # canonical ids, seriated
    values: dict[str, np.ndarray]  # register -> provinces × ingredients (NaN = no data)
    n_recipes: dict[str, dict[str, int]]  # register -> province -> recipes


def seriate(matrix: np.ndarray) -> list[int]:
    """Row order from average-linkage clustering on cosine distance, with optimal leaf
    ordering. All-zero rows (no defined cosine) keep their relative order, last."""
    nonzero = [i for i in range(len(matrix)) if np.any(matrix[i])]
    zero = [i for i in range(len(matrix)) if i not in set(nonzero)]
    if len(nonzero) <= 2:
        return nonzero + zero
    sub = matrix[nonzero]
    dist = np.clip(pdist(sub, metric="cosine"), 0.0, None)
    tree = optimal_leaf_ordering(linkage(dist, method="average"), dist)
    return [nonzero[i] for i in leaves_list(tree)] + zero


def build(profiles: Sequence[Profile], top_n: int = TOP_N) -> Heatmap:
    """Select the ingredients, seriate both axes, and lay out one matrix per register."""
    by_reg: dict[str, dict[str, Profile]] = {r: {} for r in REGISTERS}
    for p in profiles:
        by_reg.setdefault(p.register, {})[p.unit] = p
    provinces = sorted({p.unit for p in profiles})
    every = sorted({k for p in profiles for k in p.vector})
    if not provinces or not every:
        return Heatmap([], [], {r: np.empty((0, 0)) for r in REGISTERS},
                       {r: {} for r in REGISTERS})

    rows = np.array([[p.vector.get(k, 0.0) for k in every] for p in profiles])
    variance = rows.var(axis=0)
    keep = sorted(range(len(every)), key=lambda j: (-variance[j], every[j]))[:top_n]
    ingredients = [every[j] for j in keep]

    def block(register: str) -> np.ndarray:
        out = np.full((len(provinces), len(ingredients)), np.nan)
        for i, prov in enumerate(provinces):
            if (p := by_reg.get(register, {}).get(prov)) is not None:
                out[i] = [p.vector.get(k, 0.0) for k in ingredients]
        return out

    raw = {r: block(r) for r in REGISTERS}
    side_by_side = np.hstack([np.nan_to_num(raw[r]) for r in REGISTERS])
    province_order = seriate(side_by_side)
    pooled = np.vstack([np.nan_to_num(raw[r]) for r in REGISTERS])
    ingredient_order = seriate(pooled.T)

    return Heatmap(
        provinces=[provinces[i] for i in province_order],
        ingredients=[ingredients[j] for j in ingredient_order],
        values={r: raw[r][np.ix_(province_order, ingredient_order)] for r in REGISTERS},
        n_recipes={r: {u: p.n_recipes for u, p in by_reg.get(r, {}).items()}
                   for r in REGISTERS},
    )


def _panel_extent(fig: plt.Figure, axes: Sequence[plt.Axes]) -> tuple[float, float]:
    """Top and bottom of the panels as drawn, panel titles and rotated tick labels
    included, in figure fraction."""
    renderer = fig.canvas.get_renderer()  # type: ignore[attr-defined]
    boxes = [ax.get_tightbbox(renderer) for ax in axes]
    to_fig = fig.transFigure.inverted()
    top = max(to_fig.transform((0, b.y1))[1] for b in boxes if b is not None)
    bottom = min(to_fig.transform((0, b.y0))[1] for b in boxes if b is not None)
    return float(top), float(bottom)


def drawn_registers(heatmap: Heatmap) -> list[str]:
    """Registers with recipes in at least one unit, in `REGISTERS` order. A register with
    none (domestic, until interviews are loaded) gets no panel rather than an empty one."""
    return [r for r in REGISTERS if heatmap.n_recipes.get(r)]


REGION_ORDER: tuple[str, ...] = ("Central", "North", "Northeast", "South")
REGISTER_SHORT = {"official": "O", "commercial": "W", "domestic": "D"}


def render_paired(
    heatmap: Heatmap,
    out: Path,
    *,
    row_label: dict[str, str],
    column_order: Sequence[str] = REGION_ORDER,
    width_in: float = 6.7,
    height_in: float = 8.7,
) -> Path:
    """Region-level layout for the paper (2026-11-22, researcher): ingredients as rows in
    the seriated order `build` gives, one column per (region, register) with registers
    side by side inside each region, regions in `column_order`, recipe n under each
    column. Same ingredients, order and values as `render`; only the layout differs.
    Drawn at printed size (A4 text width), so every label is at least 8 pt on the page.
    No internal title: the caption carries it."""
    out.parent.mkdir(parents=True, exist_ok=True)
    registers = drawn_registers(heatmap)
    units = [u for u in column_order if u in heatmap.provinces]
    columns = [(u, r) for u in units for r in registers]
    if not columns or not heatmap.ingredients:
        raise ValueError("nothing to draw")
    unit_row = {u: i for i, u in enumerate(heatmap.provinces)}
    grid = np.column_stack([heatmap.values[r][unit_row[u]] for u, r in columns])
    n_i = len(heatmap.ingredients)
    with plt.rc_context({"font.family": font_family(), "font.size": 8}):
        fig = plt.figure(figsize=(width_in, height_in))
        fig.patch.set_facecolor(SURFACE)
        ax = fig.add_axes((0.40, 0.055, 0.44, 0.895))
        cax = fig.add_axes((0.87, 0.30, 0.025, 0.40))
        finite = grid[np.isfinite(grid)]
        vmax = float(finite.max()) if finite.size else 1.0
        image = ax.imshow(np.ma.masked_invalid(grid), cmap=CMAP, vmin=0, vmax=vmax or 1.0,
                          aspect="auto", interpolation="nearest")
        ax.set_yticks(range(n_i))
        ax.set_yticklabels([row_label.get(k, k) for k in heatmap.ingredients],
                           fontsize=8, color=RULE)
        ax.set_xticks(range(len(columns)))
        ax.set_xticklabels([f"n={heatmap.n_recipes.get(r, {}).get(u, 0)}"
                            for u, r in columns], fontsize=8, color=RULE)
        top = ax.secondary_xaxis("top")
        top.set_xticks(range(len(columns)))
        top.set_xticklabels([REGISTER_SHORT.get(r, r) for _, r in columns], fontsize=8,
                            color=TITLE_INK)
        top.tick_params(length=0)
        k = len(registers)
        for j, u in enumerate(units):
            # Fixed offset above the axes in points, not rows, so the region names stay in
            # place whatever the row count (at 60 rows this matches the old -2.6 rows).
            ax.annotate(u, xy=(j * k + (k - 1) / 2, 1), xycoords=ax.get_xaxis_transform(),
                        xytext=(0, 19.6), textcoords="offset points", ha="center",
                        va="bottom", fontsize=8.5, fontweight="bold", color=TITLE_INK,
                        annotation_clip=False)
            if j:
                ax.axvline(j * k - 0.5, color=SURFACE, linewidth=3)
        ax.tick_params(length=0)
        for spine in ax.spines.values():
            spine.set_visible(False)
        for spine in top.spines.values():
            spine.set_visible(False)
        bar = fig.colorbar(image, cax=cax)
        bar.set_label("TF-IDF weight", fontsize=8)
        bar.ax.tick_params(labelsize=8)
        fig.savefig(out, dpi=300, facecolor=SURFACE)
        plt.close(fig)
    return out


def render(
    heatmap: Heatmap,
    out: Path,
    *,
    province_label: dict[str, str],
    ingredient_label: dict[str, str],
    unit_name: str = "province",
    width_in: float = 6.9,
) -> Path:
    """Draw one panel per register with data, stacked vertically (official on top), to
    `out`. Portrait, `width_in` wide (A4 text width by default). Ingredient labels on the
    bottom panel only; recipe counts per unit go in the paper's caption, not on the figure
    (``make_figure6`` writes them to the caption JSON). With nothing to draw, write a
    figure that says so, so `make figures` always produces the file and never a misleading
    empty grid."""
    out.parent.mkdir(parents=True, exist_ok=True)
    registers = drawn_registers(heatmap)
    with plt.rc_context({"font.family": font_family()}):
        if not heatmap.provinces or not registers:
            fig, ax = plt.subplots(figsize=(width_in, 2.2))
            ax.axis("off")
            ax.text(0.0, 0.75, f"Figure 6 — {unit_name} × ingredient (TF-IDF), by register",
                    fontsize=12, fontweight="bold", color=TITLE_INK, transform=ax.transAxes)
            ax.text(0.0, 0.35, "No data yet: no recipe in v_recipes_clean has mapped "
                    "ingredients.\nThe lexicon (HD-6) has to exist first.",
                    fontsize=9.5, color=RULE, transform=ax.transAxes, va="top")
            fig.savefig(out, dpi=300, bbox_inches="tight", facecolor=SURFACE)
            plt.close(fig)
            return out

        n_p, n_i = len(heatmap.provinces), len(heatmap.ingredients)
        finite = [heatmap.values[r][np.isfinite(heatmap.values[r])] for r in registers]
        vmax = max((float(f.max()) for f in finite if f.size), default=1.0) or 1.0
        # Rows tall enough to read at region level (4 rows), compact at province level.
        row_in = 0.55 if n_p <= 8 else 0.14
        panel_in = max(row_in * n_p, 1.2)
        label_in = 1.3  # rotated ingredient labels under the bottom panel
        height = 0.7 + len(registers) * (panel_in + 0.35) + label_in
        fig, grid_axes = plt.subplots(len(registers), 1, figsize=(width_in, height),
                                      sharex=True, squeeze=False)
        axes: list[plt.Axes] = list(grid_axes[:, 0])
        fig.patch.set_facecolor(SURFACE)
        fig.subplots_adjust(hspace=0.35 / panel_in)
        image, hatched = None, False
        for ax, register in zip(axes, registers, strict=True):
            grid = heatmap.values[register]
            image = ax.imshow(np.ma.masked_invalid(grid), cmap=CMAP, vmin=0, vmax=vmax,
                              aspect="auto", interpolation="nearest")
            for i in range(n_p):
                if np.isnan(grid[i]).all():
                    hatched = True
                    ax.add_patch(Rectangle((-0.5, i - 0.5), n_i, 1, facecolor=NO_DATA_FILL,
                                           edgecolor=NO_DATA_INK, hatch="////",
                                           linewidth=0))
            ax.set_title(register, fontsize=9.5, color=TITLE_INK, loc="left")
            ax.set_yticks(range(n_p))
            ax.set_yticklabels([province_label.get(p, p) for p in heatmap.provinces],
                               fontsize=7.5 if n_p <= 8 else 6, color=RULE)
            ax.tick_params(length=0)
            for spine in ax.spines.values():
                spine.set_visible(False)
        for ax in axes[:-1]:
            ax.tick_params(labelbottom=False)
        axes[-1].set_xticks(range(n_i))
        axes[-1].set_xticklabels([ingredient_label.get(k, k) for k in heatmap.ingredients],
                                 rotation=90, fontsize=6, color=RULE)
        assert image is not None  # at least one panel was drawn
        fig.colorbar(image, ax=axes, fraction=0.025, pad=0.015, label="TF-IDF")
        # Title above the top panel's title, measured from what was drawn: fixed figure
        # fractions collide on a short figure (4 regions).
        top, _ = _panel_extent(fig, axes)
        gap = 0.08 / fig.get_figheight()  # 0.08 inch, in figure fraction
        if hatched:
            fig.legend(handles=[Patch(facecolor=NO_DATA_FILL, edgecolor=NO_DATA_INK,
                                      hatch="////", label="no recipes from this register")],
                       loc="lower right", bbox_to_anchor=(0.99, top + gap), frameon=False,
                       fontsize=8)
        fig.suptitle(f"{unit_name.capitalize()} × ingredient (TF-IDF), by register. "
                     "Both axes ordered by clustering.", x=0.01, y=top + gap, ha="left",
                     va="bottom", fontsize=10, fontweight="bold", color=TITLE_INK)
        fig.savefig(out, dpi=300, bbox_inches="tight", facecolor=SURFACE)
        plt.close(fig)
    return out
