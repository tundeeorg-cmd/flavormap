"""The font family for figures that print Thai text.

The first installed family on `THAI_FONTS` wins. DejaVu Sans is matplotlib's bundled
fallback and has no Thai glyphs, so it is last on purpose.
"""

from __future__ import annotations

from pathlib import Path

from matplotlib import font_manager

THAI_FONTS = ("Sarabun", "Thonburi", "Noto Sans Thai", "Leelawadee UI", "Tahoma")
# Sarabun (SIL OFL 1.1) ships with the paper build, so figures match the PDF on any machine.
BUNDLED = Path(__file__).resolve().parents[2] / "paper" / "dh2027" / "fonts"


def _register_bundled() -> None:
    known = {f.fname for f in font_manager.fontManager.ttflist}
    for ttf in sorted(BUNDLED.glob("*.ttf")):
        if str(ttf) not in known:
            font_manager.fontManager.addfont(str(ttf))


def font_family() -> list[str]:
    _register_bundled()
    installed = {f.name for f in font_manager.fontManager.ttflist}
    return [f for f in THAI_FONTS if f in installed] + ["DejaVu Sans"]
