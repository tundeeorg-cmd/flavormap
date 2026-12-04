"""Figure 6 (T1.20): selection, seriation and layout, on synthetic profiles. Ingredient
ids are invented placeholders, never lexicon entries."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from scripts.make_figure6 import commercial_filter
from src.analyze.rq1_registers import Profile
from src.viz.figure6 import build, drawn_registers, render, render_paired, seriate


def _p(register: str, unit: str, vector: dict[str, float], n: int = 5) -> Profile:
    return Profile(register, unit, n, vector)


def test_seriation_keeps_similar_rows_together_where_alphabetical_would_not() -> None:
    # Rows 0 and 2 are alike, as are 1 and 3: alphabetical order (0,1,2,3) interleaves them.
    m = np.array([[1, 0, 0], [0, 1, 1], [0.9, 0.1, 0], [0, 1, 0.9]])
    order = seriate(m)
    pos = {row: i for i, row in enumerate(order)}
    assert abs(pos[0] - pos[2]) == 1 and abs(pos[1] - pos[3]) == 1


def test_all_zero_rows_go_last() -> None:
    m = np.array([[0, 0], [1, 0], [0, 0], [0.9, 0.1], [0.1, 1]])
    assert seriate(m)[-2:] == [0, 2]


def test_the_top_n_ingredients_by_variance_are_kept() -> None:
    heat = build([
        _p("official", "TH-30", {"ing_flat": 0.5, "ing_varies": 1.0}),
        _p("official", "TH-50", {"ing_flat": 0.5, "ing_varies": 0.0}),
    ], top_n=1)
    assert heat.ingredients == ["ing_varies"]


def test_a_register_without_recipes_in_a_province_is_no_data_not_zero() -> None:
    heat = build([
        _p("official", "TH-30", {"ing_a": 1.0, "ing_b": 0.2}),
        _p("official", "TH-50", {"ing_a": 0.1, "ing_b": 1.0}),
        _p("commercial", "TH-30", {"ing_a": 0.5}),
    ])
    row = heat.provinces.index("TH-50")
    assert np.isnan(heat.values["commercial"][row]).all()
    assert not np.isnan(heat.values["official"][row]).any()
    th30 = heat.provinces.index("TH-30")
    col_b = heat.ingredients.index("ing_b")
    assert heat.values["commercial"][th30, col_b] == 0.0, "absent ingredient is zero, not NaN"


def test_every_panel_shares_one_province_and_one_ingredient_order() -> None:
    heat = build([
        _p("official", "TH-30", {"ing_a": 1.0}),
        _p("domestic", "TH-30", {"ing_b": 1.0}),
    ])
    assert {v.shape for v in heat.values.values()} == {(1, 2)}


def test_a_register_with_no_recipes_gets_no_panel() -> None:
    """Domestic has no interviews yet: official and commercial are drawn, stacked in
    REGISTERS order, and no empty domestic panel."""
    heat = build([
        _p("commercial", "TH-30", {"ing_a": 0.7}),
        _p("official", "TH-30", {"ing_a": 1.0, "ing_b": 0.3}),
    ])
    assert drawn_registers(heat) == ["official", "commercial"]


def test_the_threshold_filters_the_commercial_register_only() -> None:
    data = pd.DataFrame({
        "recipe_id": [1, 2, 3, 4],
        "register": ["commercial", "commercial", "commercial", "official"],
        "province_code": ["TH-30", "TH-30", "TH-50", "TH-50"],
        "canonical_id": ["ing_a"] * 4,
    })
    kept = commercial_filter(data, threshold=2)
    assert sorted(kept["recipe_id"]) == [1, 2, 4]


def test_render_writes_the_figure_and_an_honest_empty_state(tmp_path: Path) -> None:
    heat = build([
        _p("official", "TH-30", {"ing_a": 1.0, "ing_b": 0.3}),
        _p("official", "TH-50", {"ing_a": 0.2, "ing_b": 1.0}),
        _p("commercial", "TH-30", {"ing_a": 0.7}),
    ])
    full = render(heat, tmp_path / "f.png", province_label={}, ingredient_label={})
    empty = render(build([]), tmp_path / "e.png", province_label={}, ingredient_label={})
    assert full.stat().st_size > 0 and empty.stat().st_size > 0


def test_caption_block_is_counts_only() -> None:
    """The Figure 6 caption data block: counts per unit per register, no names or text."""
    import pandas as pd

    from scripts.make_figure6 import caption_block
    counts = {"official": pd.Series({"North": 33, "South": 28}),
              "commercial": pd.Series({"North": 12}), "domestic": pd.Series(dtype=int)}
    b = caption_block(counts, "region", 0, 60, 60, False)
    assert b["recipes_total"] == {"official": 61, "commercial": 12, "domestic": 0}
    assert b["units_per_register"] == {"official": 2, "commercial": 1, "domestic": 0}
    assert b["ingredients_shown"] == 60 and b["weighting"] == "tfidf"
    assert all(isinstance(v, int) for r in b["recipes_per_unit"].values()  # type: ignore[union-attr]
               for v in r.values())


def test_paired_layout_draws_one_column_per_region_and_register(tmp_path: Path) -> None:
    """The paper layout (2026-11-22): ingredients as rows, regions in the fixed order with
    official and commercial side by side, and values unchanged from `build`."""
    heat = build([
        _p("official", "North", {"ing_a": 1.0, "ing_b": 0.2}, n=3),
        _p("commercial", "North", {"ing_a": 0.1}, n=4),
        _p("official", "Central", {"ing_b": 0.9}, n=5),
        _p("commercial", "Central", {"ing_a": 0.5, "ing_b": 0.5}, n=6),
    ])
    out = render_paired(heat, tmp_path / "f.png", row_label={"ing_a": "ก (a)"})
    assert out.exists() and out.stat().st_size > 0
    assert set(heat.provinces) == {"Central", "North"}   # build itself is untouched


def test_paired_layout_refuses_an_empty_heatmap(tmp_path: Path) -> None:
    import pytest
    with pytest.raises(ValueError):
        render_paired(build([]), tmp_path / "f.png", row_label={})


def test_hd6_b_display_labels_change_figure_text_only() -> None:
    """HD-6 (b): two named overrides, chili -> chilli, first letter capitalised; the
    canonical id and the lexicon value passed in are not altered."""
    from scripts.make_figure6 import display_gloss
    assert display_gloss("ING_0050", "Parsley") == "Culantro (sawtooth coriander)"
    assert display_gloss("ING_0029", "cilantro") == "Coriander (cilantro)"
    assert display_gloss("ING_X", "chili") == "Chilli"
    assert display_gloss("ING_X", "Ground chili") == "Ground chilli"
    assert display_gloss("ING_X", "fish sauce") == "Fish sauce"
    assert display_gloss("ING_X", "Sweet chilli sauce") == "Sweet chilli sauce"
