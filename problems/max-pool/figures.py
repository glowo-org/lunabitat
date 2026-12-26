"""The figure of max-pool (D-020, D-022). The problem has no variants: the function gets p = None.

A small map and its pooled map (k = s = 2), then both again with the pattern moved by one pixel. Every
window has its colour, in the input and in the output. The numbers are not those of the Example: there
the values that a move brings in would change the output.
"""
from draw import canvas

PATTERN = {(0, 0): 9, (1, 0): 4, (2, 2): 3, (3, 2): 7}  # one pixel to the right, and each stays in its window
SIZE, K = 4, 2
COLOURS = {(0, 0): "blue", (0, 1): "orange", (1, 0): "teal", (1, 1): "purple"}  # by window

CELL, TOP, EDGE = 36, 52, 8  # a cell; the first row of the inputs; the margin
ARROW, GAP = 52, 56          # between an input and its output; between the two halves

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"in": "input", "out": "output", "moved": "moved one pixel to the right"},
    "vi": {"in": "đầu vào", "out": "đầu ra", "moved": "dời sang phải một điểm ảnh"},
}


def moved(p, lang="en"):
    """Left: the map and its output. Right: the pattern one pixel further to the right, the same output."""
    words = WORDS[lang]
    side, small = SIZE * CELL, SIZE // K * CELL
    half = side + ARROW + small
    f = canvas(2 * EDGE + 2 * half + GAP, TOP + side + EDGE)
    cells = [(i, j) for i in range(SIZE) for j in range(SIZE)]
    for step in (0, 1):
        x = {(i, j): PATTERN.get((i, j - step), 0) for i, j in cells}
        out = {w: max(x[c] for c in cells if (c[0] // K, c[1] // K) == w) for w in COLOURS}
        left = EDGE + step * (half + GAP)
        right, low = left + side + ARROW, TOP + (side - small) / 2
        f.matrix([[x[i, j] for j in range(SIZE)] for i in range(SIZE)], at=(left, TOP), cell=CELL, brackets=False,
                 fills={c: COLOURS[c[0] // K, c[1] // K] for c in cells}, dim=[c for c in cells if not x[c]],
                 strong=[c for c in cells if x[c] and x[c] == out[c[0] // K, c[1] // K]])
        f.matrix([[out[i, j] for j in range(SIZE // K)] for i in range(SIZE // K)], at=(right, low), cell=CELL,
                 brackets=False, fills=COLOURS, dim=[w for w in out if not out[w]], strong=[w for w in out if out[w]])
        f.arrow((left + side + 12, TOP + side / 2), (right - 12, TOP + side / 2), "gray", width=1.6)
        f.note((left + side / 2, TOP - 12), words["in"])
        f.note((right + small / 2, low - 12), words["out"])
        if step:
            f.note((left + side / 2, TOP - 36), words["moved"], "ink")
    return f
