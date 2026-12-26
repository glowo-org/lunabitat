"""The figure of nearest-resize (D-020, D-022). The problem has no variants: the function gets p = None.

The Example, one direction at a time: its first row (2 pixels to 4) and its first column (2 pixels to 3).
Input and output are drawn equally long, so the centre of an output pixel goes straight across into the
pixel it copies. A colour is an input pixel and all its copies. The column is there because the row alone
comes out the same when one starts from the corners of the pixels, and for the centre on a border.
"""
from draw import canvas

IMAGE = [[1, 2], [3, 4]]  # the Example
OUT_H, OUT_W = 3, 4
COLOURS = {1: "blue", 2: "orange", 3: "teal"}

CELL, THICK, GAP = 56, 58, 46  # an output pixel along the line; a strip across it; input to output
DOT, NUMBER = 15, 38           # across a strip, from the side that faces the other one: its dots, its numbers

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"in": "input", "out": "output", "row": "first row", "column": "first column"},
    "vi": {"in": "ảnh vào", "out": "ảnh ra", "row": "hàng đầu", "column": "cột đầu"},
}


def _strips(f, values, n_out, at):
    """The input strip, the output strip and the centres between them; `at(along, across)` is a point of
    the drawing, `across` counted from the outer side of the input."""
    n_in, length = len(values), n_out * CELL
    far = THICK + GAP  # where the output begins

    def cell(k, n, start, value):
        a, b = k * length / n, (k + 1) * length / n
        corners = [at(a, start), at(b, start), at(b, start + THICK), at(a, start + THICK)]
        f.polygon(corners, COLOURS[value], opacity=0.16, stroke=False)
        f.polygon(corners, "gray", opacity=0, width=1.2)

    for k, v in enumerate(values):
        cell(k, n_in, 0, v)
        f.label(at((k + 0.5) * length / n_in, THICK - NUMBER), str(v))
    for i in range(n_out):
        v = values[(2 * i + 1) * n_in // (2 * n_out)]
        centre = (i + 0.5) * CELL
        cell(i, n_out, far, v)
        f.label(at(centre, far + NUMBER), str(v))
        f.segment(at(centre, far + DOT), at(centre, THICK - DOT), COLOURS[v], width=1.8)
        for across in (far + DOT, THICK - DOT):
            f.point(at(centre, across), color=COLOURS[v], r=4)


def centres(p, lang="en"):
    """Left: the first row, input above output. Right: the first column, input left of output."""
    words = WORDS[lang]
    left, top = 62, 52
    depth, right = 2 * THICK + GAP, left + OUT_W * CELL + 84
    f = canvas(right + depth + 8, top + max(depth, OUT_H * CELL) + 8)

    _strips(f, IMAGE[0], OUT_W, lambda along, across: (left + along, top + across))
    f.note((left + OUT_W * CELL / 2, 14), f"{words['row']}, 2 → {OUT_W}", "ink")
    f.note((left - 10, top + THICK / 2), words["in"], anchor="end")
    f.note((left - 10, top + depth - THICK / 2), words["out"], anchor="end")

    _strips(f, [r[0] for r in IMAGE], OUT_H, lambda along, across: (right + across, top + along))
    f.note((right + depth / 2, 14), f"{words['column']}, 2 → {OUT_H}", "ink")
    f.note((right + THICK / 2, top - 13), words["in"])
    f.note((right + depth - THICK / 2, top - 13), words["out"])
    return f
