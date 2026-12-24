"""The figure of lu-partial-pivoting (D-020). The problem has no variants: it gets p = None.

Matrices are drawn as grids of cells (`Plane.matrix`) on a canvas in pixels (`canvas`), one colour for
one role, as in eliminate-by-hand: blue is a pivot (and the pale blue band the part of a column that is
searched for it), orange the multiplier that cleared an entry, gray a finished part. A small gray tag
left of a row says where the row was in A, so a row can be followed as it moves; an arc on the right with
two heads exchanges two rows.
"""
from draw import canvas, row

CW, CH = 46, 30   # a cell, in pixels
TAG = 26          # room for the tags left of a matrix
ARC = 34          # room for an exchange arc right of a matrix
TOP = 10          # room above a matrix
PALE = "blue"     # the searched part of a column: pale blue at the matrix's usual shade; its pivot is strong

EXAMPLE = [[0, 4, 1], [2, 1, 3], [-4, 2, 2]]  # the Example of the statement

WORDS = {
    "en": {"step0": "$A$: search column 0", "step1": "after step 0: search column 1", "step2": "after step 1"},
    "vi": {"step0": "$A$: xét cột 0", "step1": "sau bước 0: xét cột 1", "step2": "sau bước 1"},
}


def _words(lang):
    return WORDS.get(lang, WORDS["en"])


def _tags(f, tags, x, y, ch=CH):
    """Where each row was in A: a small gray number left of the row."""
    for i, t in enumerate(tags):
        cx, cy = x - TAG / 2 - 2, y + (i + 0.5) * ch
        f.polygon([(cx - 8, cy - 9), (cx + 8, cy - 9), (cx + 8, cy + 9), (cx - 8, cy + 9)], "gray", opacity=0.08,
                  width=1)
        f.note((cx, cy), str(t), "gray")


def _swap(f, x, a, b, y, ch=CH, colour="blue"):
    """An arc right of the matrix (its right edge at the pixel x) with a head at each end: rows a and b
    change places."""
    ya, yb = y + (a + 0.5) * ch, y + (b + 0.5) * ch
    r = (yb - ya) / 2
    centre = (x + 6, (ya + yb) / 2)
    f.turn_arrow(centre, r, 0, 90, colour, width=1.8)
    f.turn_arrow(centre, r, 0, -90, colour, width=1.8)


def _band(i0, i1, j):
    return {(i, j): PALE for i in range(i0, i1)}


def example_steps(p, lang="en"):
    """The Example's matrix through both steps: each row tagged with where it was in A; the searched
    column, its pivot (blue) and the exchange; cleared cells holding their multiplier (orange), which
    moves with its row. A finished pivot is gray, like the rest of a finished row. The last tags are perm."""
    words = _words(lang)
    y = TOP + 14
    height = y + 3 * CH + 8
    cell = (CW, CH)

    s0 = canvas(TAG + 3 * CW + ARC + 8, height)
    _tags(s0, [0, 1, 2], TAG, y)
    s0.matrix(EXAMPLE, at=(TAG, y), cell=cell, fills={**_band(0, 3, 0), (2, 0): "blue"}, strong=[(2, 0)],
              colors={(2, 0): "blue"})
    _swap(s0, TAG + 3 * CW, 0, 2, y)

    # after step 0: rows 0 and 2 exchanged, column 0 cleared; the cleared cells show their multipliers
    mult = {(1, 0): "orange", (2, 0): "orange"}
    m1 = [[-4, 2, 2], [-0.5, 2, 4], [0, 4, 1]]
    s1 = canvas(TAG + 3 * CW + ARC + 8, height)
    _tags(s1, [2, 1, 0], TAG, y)
    s1.matrix(m1, at=(TAG, y), cell=cell, fills={(0, 0): "gray", **mult, **_band(1, 3, 1), (2, 1): "blue"},
              strong=[(2, 1)], colors={**mult, (2, 1): "blue"}, dim=[(0, 0), (0, 1), (0, 2)])
    _swap(s1, TAG + 3 * CW, 1, 2, y)

    # after step 1: every row finished; the multipliers are L below the diagonal, the rest is U
    mult = {(1, 0): "orange", (2, 0): "orange", (2, 1): "orange"}
    m2 = [[-4, 2, 2], [0, 4, 1], [-0.5, 0.5, 3.5]]
    left = TAG + 8  # room for the word above the tags
    s2 = canvas(left + 3 * CW + 12, height)
    _tags(s2, [2, 0, 1], left, y)
    s2.note((left - TAG / 2 - 2, y - 11), "perm", "gray")
    s2.matrix(m2, at=(left, y), cell=cell, fills=mult, colors=mult)
    return row(s0, s1, s2, between="→", gap=44, captions=[words["step0"], words["step1"], words["step2"]])
