"""The figure of document-corners (D-020, D-022). The problem has no variants: the function gets p = None.

A made sheet (white) on a desk (gray), turned and slightly distorted, with its four corners named by the
rule of the page. Blue is the sum x + y, orange the difference x - y; every number comes from SHEET.
"""
from draw import Plane

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"min": "smallest", "max": "largest"},
    "vi": {"min": "nhỏ nhất", "max": "lớn nhất"},
}

WIDTH, HEIGHT = 480, 310
SHEET = [(150, 62), (362, 104), (335, 254), (116, 206)]  # pixels (x, y), clockwise on the screen
HALF = 52  # how far a dashed line runs from its corner, along x and along y


def four_corners(p, lang="en"):
    """The sheet, its corners TL, TR, BR, BL, and through each the line of equal x + y or x - y."""
    words = WORDS[lang]
    f = Plane(x=(0, WIDTH), y=(0, HEIGHT), y_down=True, scale=1, pad=22)
    f.polygon([(0, 0), (WIDTH, 0), (WIDTH, HEIGHT), (0, HEIGHT)], "#e3e6eb", opacity=1, stroke=False)
    f.polygon(SHEET, "#ffffff", opacity=1, stroke=False)
    f.polygon(SHEET, "ink", opacity=0, width=1.6)
    f.arrow((0, 0), (70, 0), "gray", width=1.6)
    f.arrow((0, 0), (0, 70), "gray", width=1.6)
    f.label((70, 0), "x", "gray", offset=(11, 0))
    f.label((0, 70), "y", "gray", offset=(0, 12))

    # name, sign of y, which extreme, the side of the corner that is away from the sheet (x, y)
    for name, sign, pick, right, down in [("TL", 1, min, -1, -1), ("TR", -1, max, 1, -1),
                                          ("BR", 1, max, 1, 1), ("BL", -1, min, -1, 1)]:
        x, y = corner = pick(SHEET, key=lambda c: c[0] + sign * c[1])
        color = "blue" if sign > 0 else "orange"
        f.segment((x - HALF, y + sign * HALF), (x + HALF, y - sign * HALF), color, width=1.8, dashed=True)
        f.point(corner, r=4.5)
        f.label(corner, name, offset=(-right * 22, -down * 17), upright=True)
        value = f"x {'+' if sign > 0 else '−'} y = {x + sign * y}".replace("-", "−")
        anchor = "start" if right > 0 else "end"
        f.label(corner, value, color, offset=(right * 18, down * 16 - 8), anchor=anchor)
        f.note(corner, words["min" if pick is min else "max"], color, offset=(right * 18, down * 16 + 8), anchor=anchor)
    return f
