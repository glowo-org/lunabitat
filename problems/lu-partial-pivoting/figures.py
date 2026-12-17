"""Figures of lu-partial-pivoting (D-020). The problem has no variants: every function gets p = None.

Matrices are drawn as grids of cells (`Plane.matrix`) on a canvas in pixels (`canvas`), one colour
for one role on every figure, as in eliminate-by-hand: blue is a pivot (and the pale blue band the
part of a column that is searched for it), orange an entry a step clears and, once cleared, the
multiplier that cleared it, gray a zero or a finished part, purple the block a step changes, red a
number that went wrong. A small gray tag left of a row says where the row was in A, so a row can be
followed as it moves; an arc on the right with two heads exchanges two rows.

Every matrix here is either the statement's own (the 2 x 2 with 1e-20, the 3 x 3 of the Example, whose
factors the Example prints) or made up for the figure; L and U of the output are drawn with letters.
"""
from draw import canvas, row

CW, CH = 46, 30   # a cell, in pixels
TAG = 26          # room for the tags left of a matrix
ARC = 34          # room for an exchange arc right of a matrix
TOP = 10          # room above a matrix
PALE = "blue"     # the searched part of a column: pale blue at the matrix's usual shade; its pivot is strong

EXAMPLE = [[0, 4, 1], [2, 1, 3], [-4, 2, 2]]  # the Example of the statement
STEP = [[6, -2, 1, 3, 4],                      # pivot_search: a 5 x 5 matrix at step 2, made up
        [0, 5, 2, -1, 3],
        [0, 0, 2, 4, -1],
        [0, 0, -3, 1, 2],
        [0, 0, -7, 2, 5]]

WORDS = {
    "en": {"search": "search column 2",
           "mults": "multipliers $3/7$ and $-2/7$",
           "step0": "$A$: search column 0", "step1": "after step 0: search column 1", "step2": "after step 1",
           "no_swap": "no exchange", "swap": "rows exchanged first",
           "not_a": "$A$ has 1 here", "a_row": "row {} of $A$",
           "row0": "row 0", "rows_l": "rows 1 to $n$", "rows_u": "rows $n + 1$ to $2n$",
           "pivot_row": "pivot row", "mult_col": "multipliers", "block": "this block changes"},
    "vi": {"search": "tìm trong cột 2",
           "mults": "hệ số nhân $3/7$ và $-2/7$",
           "step0": "$A$: tìm trong cột 0", "step1": "sau bước 0: tìm trong cột 1", "step2": "sau bước 1",
           "no_swap": "không đổi chỗ", "swap": "đổi chỗ hai hàng trước",
           "not_a": "$A$ có số 1 ở đây", "a_row": "hàng {} của $A$",
           "row0": "hàng 0", "rows_l": "hàng 1 đến $n$", "rows_u": "hàng $n + 1$ đến $2n$",
           "pivot_row": "hàng trụ", "mult_col": "hệ số nhân", "block": "khối này thay đổi"},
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


# ---- why rows have to move: the 2 x 2 matrix with 1e-20

def tiny_pivot(p, lang="en"):
    """L, U and their product, without an exchange (top) and with the rows exchanged first (bottom).
    Top: the multiplier 10^20 makes the 1 disappear, so L U has 0 where A has 1. Bottom: L U is A with
    its rows exchanged, exact."""
    words = _words(lang)
    cell = (62, 32)
    cw, ch = cell
    sign = 34
    lines = [
        (words["no_swap"],
         [["1", "0"], ["10^{20}", "1"]], [["10^{-20}", "1"], ["0", "-10^{20}"]], [["10^{-20}", "1"], ["1", "0"]],
         "red", {(1, 1): "red"}, None),
        (words["swap"],
         [["1", "0"], ["10^{-20}", "1"]], [["1", "1"], ["0", "1"]], [["1", "1"], ["10^{-20}", "1"]],
         "orange", {}, (1, 0)),
    ]
    left = TAG + 6
    width = left + 3 * 2 * cw + 2 * sign + 100
    block = 22 + 2 * ch + 22
    f = canvas(width, 2 * block + 4)
    for k, (title, L, U, P, multiplier, wrong, tags) in enumerate(lines):
        y = k * block + 26
        f.note((left - TAG, y - 15), title, "ink", anchor="start")
        x = left
        f.matrix(L, at=(x, y), cell=cell, fills={(1, 0): multiplier, (0, 1): "gray"}, colors={(1, 0): multiplier},
                 dim=[(0, 1)])
        x += 2 * cw + sign
        f.label((x - sign / 2, y + ch), "·", "gray")
        f.matrix(U, at=(x, y), cell=cell, fills={(1, 0): "gray"}, dim=[(1, 0)], colors=wrong)
        x += 2 * cw + sign
        f.label((x - sign / 2, y + ch), "=", "gray")
        f.matrix(P, at=(x, y), cell=cell, fills=wrong, colors=wrong, strong=list(wrong))
        if tags:  # the product is A with its rows exchanged: the tags say where each row was
            for i, t in enumerate(tags):
                f.note((x + 2 * cw + 12, y + (i + 0.5) * ch), words["a_row"].format(t), "gray", anchor="start")
        else:
            f.note((x + 2 * cw + 12, y + 1.5 * ch), words["not_a"], "red", anchor="start")
    return f


# ---- partial pivoting: search the column, exchange two rows

def pivot_search(p, lang="en"):
    """A 5 x 5 matrix at step 2: rows 0 and 1 finished, column 2 searched on and below the diagonal,
    -7 the largest in size; then rows 2 and 4 exchanged, -7 the pivot and the two entries it clears."""
    words = _words(lang)
    n = len(STEP)
    done = [(i, j) for i in range(2) for j in range(n)] + [(i, j) for j in range(2) for i in range(j + 1, n)]
    zeros = {(i, j): "gray" for j in range(2) for i in range(j + 1, n)}
    y = TOP + 14

    before = canvas(TAG + n * CW + ARC + 8, y + n * CH + 8)
    before.matrix(STEP, at=(TAG, y), cell=(CW, CH), fills={**zeros, **_band(2, n, 2), (4, 2): "blue"}, dim=done,
                  strong=[(4, 2)], colors={(4, 2): "blue"})
    before.note((TAG + 2.5 * CW, y - 12), words["search"], "blue")
    _swap(before, TAG + n * CW, 2, 4, y)

    after_m = [STEP[0], STEP[1], STEP[4], STEP[3], STEP[2]]
    after = canvas(TAG + n * CW + 12, y + n * CH + 8)
    after.matrix(after_m, at=(TAG, y), cell=(CW, CH), fills={**zeros, (2, 2): "blue", (3, 2): "orange", (4, 2): "orange"},
                 dim=done, strong=[(2, 2)], colors={(2, 2): "blue", (3, 2): "orange", (4, 2): "orange"})
    after.note((TAG + 2.5 * CW, y - 12), words["mults"], "orange")
    return row(before, after, between="→", gap=56)


# ---- what comes out: perm, L and U stacked

def output_layout(p, lang="en"):
    """The array solve returns, for n = 4: perm in row 0, then L (ones on the diagonal, zeros above,
    multipliers below), then U (pivots on the diagonal, zeros below)."""
    words = _words(lang)
    n, cw, ch = 4, 44, 26
    M, fills, dim, colors = [[f"p_{j}" for j in range(n)]], {}, [], {}
    for i in range(n):
        line = []
        for j in range(n):
            r = 1 + i
            if j < i:
                line.append(f"\\ell_{{{i}{j}}}")
                fills[(r, j)], colors[(r, j)] = "orange", "orange"
            elif j == i:
                line.append("1")
            else:
                line.append("0")
                fills[(r, j)] = "gray"
                dim.append((r, j))
        M.append(line)
    for i in range(n):
        line = []
        for j in range(n):
            r = 1 + n + i
            if j < i:
                line.append("0")
                fills[(r, j)] = "gray"
                dim.append((r, j))
            else:
                line.append(f"u_{{{i}{j}}}")
                if j == i:
                    fills[(r, j)], colors[(r, j)] = "blue", "blue"
        M.append(line)
    left, right = 128, 50
    f = canvas(left + n * cw + right, (2 * n + 1) * ch + 12)
    y = 6
    f.matrix(M, at=(left, y), cell=(cw, ch), fills=fills, dim=dim, colors=colors)
    for k in (1, n + 1):  # lines between the three parts
        f.segment((left, y + k * ch), (left + n * cw, y + k * ch), "ink", width=1.4)
    parts = [(0, 1, words["row0"], "perm"), (1, n + 1, words["rows_l"], "L"), (n + 1, 2 * n + 1, words["rows_u"], "U")]
    for a, b, rows, name in parts:
        mid = y + (a + b) / 2 * ch
        f.note((left - 12, mid), rows, "gray", anchor="end")
        if b - a > 1:  # a brace on the right: a bar with two short ends
            x = left + n * cw + 12
            f.segment((x, y + a * ch + 3), (x, y + b * ch - 3), "gray", width=1.2)
            f.segment((x - 4, y + a * ch + 3), (x, y + a * ch + 3), "gray", width=1.2)
            f.segment((x - 4, y + b * ch - 3), (x, y + b * ch - 3), "gray", width=1.2)
        if name == "perm":
            f.note((left + n * cw + 12, mid), "perm", "ink", anchor="start")
        else:
            f.label((left + n * cw + 24, mid), name, "ink", anchor="start")
    return f


# ---- the Example, step by step

def example_steps(p, lang="en"):
    """The Example's matrix through both steps: each row tagged with where it was in A; the searched
    column, its pivot (blue) and the exchange; cleared cells holding their multiplier (orange), which
    moves with its row. A finished pivot is gray, like the rest of a finished row."""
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
    s2 = canvas(TAG + 3 * CW + 12, height)
    _tags(s2, [2, 0, 1], TAG, y)
    s2.matrix(m2, at=(TAG, y), cell=cell, fills=mult, colors=mult)
    return row(s0, s1, s2, between="→", gap=44, captions=[words["step0"], words["step1"], words["step2"]])


# ---- the Note: one step is one block

def block_update(p, lang="en"):
    """Step 1 of a 5 x 5 elimination in colours only: the pivot (blue), the rest of its row (pale blue),
    the column of multipliers under it (orange), and the block they change (purple)."""
    words = _words(lang)
    n, k, c = 5, 1, 28
    left, top = 92, 24
    f = canvas(left + n * c + 110, top + n * c + 14)
    fills = {}
    for i in range(n):
        for j in range(n):
            fills[(i, j)] = ("gray" if i < k or j < k else "blue" if i == k else "orange" if j == k else "purple")
    f.matrix([[""] * n for _ in range(n)], at=(left, top), cell=c, fills=fills, strong={(k, k)},
             outline=((k + 1, k + 1), (n - 1, n - 1)), brackets=False)
    f.note((left + (k + 1 + n) / 2 * c, top - 10), words["pivot_row"], "blue")
    f.note((left - 8, top + (k + 1 + n) / 2 * c), words["mult_col"], "orange", anchor="end")
    f.note((left + n * c + 10, top + (k + 1 + n) / 2 * c), words["block"], "purple", anchor="start")
    return f
