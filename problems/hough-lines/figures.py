"""The figure of hough-lines (D-020, D-022). The problem has no variants: the function gets p = None.

A small edge map, y down, and its vote table, rho down as the rows of the array. A pixel and the curve
of its votes share a colour and a letter; the line 3x + 4y = 50 (rho = 10, theta = 53 degrees), its
normal and its place in the table are in ink. Every curve is rho = x cos(theta) + y sin(theta).
"""
import math

from draw import canvas

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"map": "edge map", "table": "vote table"},
    "vi": {"map": "bản đồ cạnh", "table": "bảng phiếu"},
}

COLUMNS, ROWS = 17, 14
PIXELS = [("A", (2, 11), "blue"), ("B", (10, 5), "orange"), ("C", (14, 2), "teal"), ("Q", (7, 3), "purple")]
RHO, THETA = 10, math.atan2(4, 3)  # the line through A, B and C; Q is off it


def _edge_map(f, left, top, cell):
    """The pixels as cells, the line, and its normal from the origin, the centre of pixel (0, 0)."""
    def spot(x, y):
        return left + (x + 0.5) * cell, top + (y + 0.5) * cell

    def square(x0, y0, x1, y1, **look):
        f.polygon([spot(x0 - 0.5, y0 - 0.5), spot(x1 + 0.5, y0 - 0.5), spot(x1 + 0.5, y1 + 0.5), spot(x0 - 0.5, y1 + 0.5)], **look)

    for y in range(ROWS):
        for x in range(COLUMNS):
            square(x, y, x, y, color="light", opacity=0, width=0.6)
    square(0, 0, COLUMNS - 1, ROWS - 1, color="gray", opacity=0, width=1)

    def on_line(x):
        return x, (RHO - x * math.cos(THETA)) / math.sin(THETA)

    foot = (RHO * math.cos(THETA), RHO * math.sin(THETA))
    f.segment(spot(*on_line(-0.5)), spot(*on_line(16.5)), "ink", width=1.6)
    f.arrow(spot(0, 0), spot(4, 0), "gray", width=1.4)
    f.arrow(spot(0, 0), spot(0, 4), "gray", width=1.4)
    f.label(spot(4, 0), "x", "gray", offset=(11, 0))
    f.label(spot(0, 4), "y", "gray", offset=(0, 13))
    f.arrow(spot(0, 0), spot(*foot), "ink", width=1.8)
    f.label(spot(foot[0] * 0.62, foot[1] * 0.62), "\\rho", offset=(-13, 7))
    f.right_angle(spot(*foot), spot(0, 0), spot(*on_line(10)))
    f.angle(spot(0, 0), spot(4, 0), spot(*foot), "ink", label="\\theta", radius=30)
    for name, (x, y), color in PIXELS:
        square(x, y, x, y, color=color, opacity=0.9, stroke=False)
        f.label(spot(x, y), name, color, offset=(-14, -15))


def _vote_table(f, left, top, width, tall):
    """The curve of each pixel over theta from 0 to pi, and the point where three of them meet."""
    reach = math.ceil(math.hypot(ROWS - 1, COLUMNS - 1))  # D of the page

    def spot(theta, rho):
        return left + theta / math.pi * width, top + (rho + reach) / (2 * reach) * tall

    f.polygon([spot(0, -reach), spot(math.pi, -reach), spot(math.pi, reach), spot(0, reach)], "gray", opacity=0, width=1)
    f.segment(spot(0, 0), spot(math.pi, 0), "light", width=1)
    for rho in (-10, 0, 10):
        f.note(spot(0, rho), str(rho).replace("-", "−"), offset=(-6, 0), anchor="end")
    f.label(spot(0, -reach), "\\rho", "gray", offset=(-12, 8))
    for theta, text in ((0, "0"), (math.pi / 2, "$\\pi/2$"), (math.pi, "$\\pi$")):
        f.note(spot(theta, reach), text, offset=(0, 12))
    f.label(spot(math.pi * 0.75, reach), "\\theta", "gray", offset=(0, 12))

    for name, (x, y), color in PIXELS:
        votes = [spot(t, x * math.cos(t) + y * math.sin(t)) for t in (math.pi * k / 60 for k in range(61))]
        for a, b in zip(votes, votes[1:]):
            f.segment(a, b, color, width=2)
        f.label(votes[-1], name, color, offset=(12, 0))
    f.segment(spot(0, RHO), spot(THETA, RHO), "ink", width=1, dashed=True)
    f.segment(spot(THETA, RHO), spot(THETA, reach), "ink", width=1, dashed=True)
    f.note(spot(THETA, reach), f"{math.degrees(THETA):.0f}°", "ink", offset=(0, 12))
    f.point(spot(THETA, RHO), r=5)


def votes(p, lang="en"):
    """Three edge pixels on a line and one off it; their votes, and where three of the curves meet."""
    f, w = canvas(692, 296), WORDS[lang]
    _edge_map(f, 6, 26, 18)
    _vote_table(f, 368, 26, 296, 252)
    f.label((6 + 9 * COLUMNS, 12), w["map"], upright=True)
    f.label((368 + 148, 12), w["table"], upright=True)
    return f
