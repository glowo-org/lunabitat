"""The figure of stereo-disparity (D-020, D-022). The problem has no variants: the function gets p = None.

One row of both images. Gray is data here: a scene point has the same gray in both strips. Orange is the
near panel, blue a point of the far wall. Where every pixel lands, and which wall pixels the panel hides,
is worked out from the two disparities.
"""
from draw import canvas, grey

WALL, PANEL = 1, 5  # the two disparities
FIRST, LAST = 9, 12  # the panel's columns in the left image
NEAR, FAR = 11, 14  # the left columns of the two points that are followed
N = 16

# brightness of the wall by left column (one more than the strip shows: the right camera sees it), and of the panel
WALL_ROW = [0.62, 0.35, 0.8, 0.5, 0.95, 0.3, 0.7, 0.45, 0.88, 0.4, 0.75, 0.25, 0.6, 0.9, 0.38, 0.72, 0.5]
PANEL_ROW = [0.85, 0.42, 0.68, 0.3]

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"near": "near: $d = {}$", "far": "far: $d = {}$"},
    "vi": {"near": "gần: $d = {}$", "far": "xa: $d = {}$"},
}


def _views():
    """The brightness of the row in both images, and the left columns of the wall that the panel hides."""
    left, right = WALL_ROW[:N], WALL_ROW[WALL : N + WALL]  # the wall point of column x lands at x - WALL
    for k, v in enumerate(PANEL_ROW):
        left[FIRST + k] = v
        right[FIRST + k - PANEL] = v
    covered = range(FIRST - PANEL, LAST - PANEL + 1)  # the panel's columns in the right image
    return left, right, [x for x in range(FIRST) if x - WALL in covered]


def one_row(p, lang="en"):
    words = WORDS[lang]
    cell, x0, top, gap = 37, 78, 24, 72
    low = top + cell + gap  # the top of the right strip
    f = canvas(x0 + N * cell + 14, low + cell + 24)
    left, right, hidden = _views()

    def box(first, last, y, **look):
        a, b = x0 + first * cell, x0 + (last + 1) * cell
        f.polygon([(a, y), (b, y), (b, y + cell), (a, y + cell)], **look)

    def middle(x):
        return x0 + (x + 0.5) * cell

    for name, y, values, number in (("left[y, x]", top, left, top - 12), ("right[y, x]", low, right, low + cell + 13)):
        f.note((x0 - 10, y + cell / 2), name, "ink", anchor="end")
        for x, v in enumerate(values):
            box(x, x, y, color=grey(v), opacity=1, stroke=False)
            box(x, x, y, color="#ffffff", opacity=0, width=1)
            f.note((middle(x), number), str(x))
    for x in hidden:
        for t in (1 / 3, 2 / 3, 1):  # hatching, corner to corner across the cell
            a, y = x0 + x * cell, top
            f.segment((a, y + t * cell), (a + t * cell, y), "ink", width=1)
            if t < 1:
                f.segment((a + t * cell, y + cell), (a + cell, y + t * cell), "ink", width=1)
    box(FIRST, LAST, top, color="orange", opacity=0, width=2.6)
    box(FIRST - PANEL, LAST - PANEL, low, color="orange", opacity=0, width=2.6)

    turn = top + cell + gap / 2 + 4  # the height of the arrows
    for x, d, color, word in ((NEAR, PANEL, "orange", "near"), (FAR, WALL, "blue", "far")):
        f.point((middle(x), top + cell / 2), color=color, r=5)
        f.point((middle(x - d), low + cell / 2), color=color, r=5)
        f.segment((middle(x), top + cell / 2), (middle(x), turn), color, width=1.4, dashed=True)
        f.segment((middle(x - d), turn), (middle(x - d), low + cell / 2), color, width=1.4, dashed=True)
        f.arrow((middle(x), turn), (middle(x - d), turn), color, width=2.4)
        if word == "near":
            f.label((middle(x - d / 2), turn - 14), words[word].format(d), color, upright=True)
        else:  # its arrow is too short to carry the words
            f.label((middle(x) + 8, turn), words[word].format(d), color, anchor="start", upright=True)
    return f
