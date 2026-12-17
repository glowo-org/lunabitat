"""Figures of eliminate-by-hand (D-020).

Two kinds of figure. Planes show the matches: the starting points in ink with a gray triangle, their
landing points in green with a green triangle, and a dashed gray arrow from each point to where it
must land. In `your_warp` the lines of constant x are teal and those of constant y gray, before and
after the map. In `left_behind` the x' your row of the map gives is green, a miss red.

Matrices are drawn with `draw.matrix` / `Plane.matrix`, one look for one role on every page: a pivot
is blue and `strong`; an entry that a step clears is orange (and, in L, the multiplier that cleared
it); a zero that a step made, or a part that is finished, has gray numbers (`dim`) and a gray cell;
the smaller system that is left is outlined in purple; a right-hand side is green, after a bar; the
row being solved in back substitution is a gray band; in `on_a_line` the row that comes out all zero
is red, the failure the page warns about.

Briefs draw the givens only: the matches, M, the matrices of earlier checkpoints, and the shape of a
method with letters in place of numbers. The multipliers, M_1, U, z, L and the map are drawn on the
after pages of the checkpoints that ask for them, never before.
"""
import math
from fractions import Fraction

import numpy as np

from draw import Plane, canvas, fit, matrix, row

# the overview's example: a picture whose corners (0, 0), (4, 0) and (0, 3) are dragged; no variant
# has a starting point with x = 0, so this is nobody's answer
PICTURE = [(0, 0), (4, 0), (4, 3), (0, 3)]
DRAGGED = [(1.5, 0.5), (6, 2.5), (0, 4.5)]  # where (0, 0), (4, 0) and (0, 3) are dragged to
# the 2 x 2 example of checkpoint 1: row 2 - 6 row 1. None of the 30 variants has 6 as a multiplier
EXAMPLE = [[2, 1], [12, 7]]
LINE = [(1, 1), (2, 3), (3, 5)]  # three points on one line (no variant's points are)
TEAL, GRAYISH = "#5fb8af", "#949aa4"  # the lines x = k and y = k, and where the map takes them

WORDS = {
    "en": {"before": "before", "after": "after",
           "solve_c": "1. row 3: $c$", "solve_b": "2. row 2: $b$", "solve_a": "3. row 1: $a$",
           "forward": "$Lz = y'$: top down", "back": "$Uw = z$: bottom up",
           "asked": "the match asks", "yours": "your row gives", "behind": "$Uw = x'$ gives"},
    "vi": {"before": "trước", "after": "sau",
           "solve_c": "1. hàng 3: $c$", "solve_b": "2. hàng 2: $b$", "solve_a": "3. hàng 1: $a$",
           "forward": "$Lz = y'$: từ trên xuống", "back": "$Uw = z$: từ dưới lên",
           "asked": "cặp điểm yêu cầu", "yours": "hàng của bạn cho", "behind": "$Uw = x'$ cho"},
}


def _words(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- the arithmetic, in fractions (the same steps as the pages; nothing is read from ref.py)

def _eliminate(p):
    """The multipliers, M_1, U and L of the variant: no row exchanges, no rescaling."""
    M = [[Fraction(v) for v in r] for r in p["M"]]
    l21, l31 = M[1][0] / M[0][0], M[2][0] / M[0][0]
    M1 = [M[0], [v - l21 * t for v, t in zip(M[1], M[0])], [v - l31 * t for v, t in zip(M[2], M[0])]]
    l32 = M1[2][1] / M1[1][1]
    U = [M1[0], M1[1], [v - l32 * t for v, t in zip(M1[2], M1[1])]]
    return {"M": M, "M1": M1, "U": U, "l21": l21, "l31": l31, "l32": l32,
            "L": [[Fraction(1), 0, 0], [l21, Fraction(1), 0], [l31, l32, Fraction(1)]]}


def _forward(e, b):
    z1 = Fraction(b[0])
    z2 = b[1] - e["l21"] * z1
    return [z1, z2, b[2] - e["l31"] * z1 - e["l32"] * z2]


def _back(U, z):
    c = z[2] / U[2][2]
    b = (z[1] - U[1][2] * c) / U[1][1]
    return [(z[0] - U[0][1] * b - U[0][2] * c) / U[0][0], b, c]


def _map(p):
    """The two rows of the map, (a, b, c) and (d, e, f), as fractions."""
    e = _eliminate(p)
    return [_back(e["U"], _forward(e, p["xs"])), _back(e["U"], _forward(e, p["ys"]))]


def _apply(A, q):
    return (float(A[0][0] * q[0] + A[0][1] * q[1] + A[0][2]), float(A[1][0] * q[0] + A[1][1] * q[1] + A[1][2]))


def _text(v) -> str:
    """A number as a label writes it: 3, -3/2."""
    v = Fraction(v)
    s = str(abs(v.numerator)) if v.denominator == 1 else f"{abs(v.numerator)}/{v.denominator}"
    return ("-" if v < 0 else "") + s


BELOW = [(1, 0), (2, 0), (2, 1)]   # the places below the diagonal
ABOVE = [(0, 1), (0, 2), (1, 2)]
DIAGONAL = [(0, 0), (1, 1), (2, 2)]


def _cleared(cells):
    """Cells that a step has made zero: a gray cell, a gray number."""
    return {"fills": {c: "gray" for c in cells}, "dim": list(cells)}


# ---- the overview: three dragged corners carry the whole picture

def _picture_lines(A=None):
    """The inner lines and the outline of the overview's picture, carried by A when it is given."""
    w, h = 4, 3
    lines = [((x, 0), (x, h)) for x in range(1, w)] + [((0, y), (w, y)) for y in range(1, h)]
    out = [(PICTURE[k], PICTURE[(k + 1) % 4]) for k in range(4)]
    move = (lambda q: _apply(A, q)) if A else (lambda q: q)
    return [(move(a), move(b)) for a, b in lines], [(move(a), move(b)) for a, b in out]


def _solve3(src, dst):
    """The affine map (2 x 3) that sends the three points src to dst (for the overview's fixed example)."""
    M = np.array([[x, y, 1] for x, y in src], float)
    return np.linalg.solve(M, np.array(dst, float)).T.tolist()


def drag_corners(p, lang="en"):
    """A picture with three of its corners marked, and the same picture after an affine map that drags
    those corners elsewhere: its lines stay straight and parallel. Labels stay off the picture."""
    src = [PICTURE[0], PICTURE[1], PICTURE[3]]
    A = _solve3(src, DRAGGED)
    panels = []
    for M, corners, colour in ((None, src, "ink"), (A, DRAGGED, "green")):
        f = Plane(x=(-1, 7.5), y=(-1, 7.5), scale=27, pad=12)
        f.grid()
        inner, outer = _picture_lines(M)
        shape = [a for a, _ in outer]
        f.polygon(shape, "gray", opacity=0.12, stroke=False)
        for a, b in inner:
            f.segment(a, b, "gray", width=1)
        for a, b in outer:
            f.segment(a, b, "ink", width=1.8)
        avoid = inner + outer
        if M:
            for q, d in zip(src, DRAGGED):
                f.point(q, color="light", r=3)
                f.arrow(q, d, "gray", width=1.2, dashed=True)
                avoid += [(q, d), q]
        for k, q in enumerate(corners):
            f.point(q, color=colour)
        for k, q in enumerate(corners):
            f.label(q, str(k + 1), colour, **f.place(q, str(k + 1), avoid, inside=[shape]))
        panels.append(f)
    words = _words(lang)
    return row(*panels, between="→", captions=[words["before"], words["after"]], gap=40)


# ---- checkpoint 1

def _triangle(f, pts, color, names, avoid=()):
    """A triangle with its corners named, the names outside it and clear of `avoid`."""
    f.polygon(pts, "gray" if color == "ink" else color, opacity=0.1, width=1.4)
    edges = [(pts[k], pts[(k + 1) % 3]) for k in range(3)] + list(avoid)
    for q in pts:
        f.point(q, color=color)
    for q, name in zip(pts, names):
        f.label(q, name, color, **f.place(q, name, edges, inside=[pts]))


def your_matches(p, lang="en"):
    """The three starting points (ink) and their landing points (green) in one plane, a dashed arrow
    from each point to where it must land."""
    src, dst = [tuple(q) for q in p["src"]], [tuple(q) for q in p["dst"]]
    x, y, s = fit(src + dst + [(0, 0)], 400, high=30, low=12, clear=18)
    f = Plane(x=x, y=y, scale=s, pad=22)
    f.grid().axes()
    f.numbers(2 if s < 20 else 1)
    arrows = list(zip(src, dst))
    for q, d in arrows:
        f.arrow(q, d, "gray", width=1.2, dashed=True)
    for pts, color in ((src, "ink"), (dst, "green")):
        f.polygon(pts, "gray" if color == "ink" else color, opacity=0.1, width=1.2)
        for q in pts:
            f.point(q, color=color)
    edges = [(t[k], t[(k + 1) % 3]) for t in (src, dst) for k in range(3)] + arrows + src + dst
    for pts, color, names in ((src, "ink", ["1", "2", "3"]), (dst, "green", ["1'", "2'", "3'"])):
        for q, name in zip(pts, names):
            f.label(q, name, color, **f.place(q, name, edges, inside=[src, dst]))
    return f


def example_step(p, lang="en"):
    """The 2 x 2 example: the pivot 2 and the entry 12 below it, then row 2 - 6 row 1 clears it."""
    before = matrix(EXAMPLE, fills={(0, 0): "blue", (1, 0): "orange"}, strong={(0, 0)})
    after = matrix([[2, 1], [0, 1]], fills={(0, 0): "blue", (1, 0): "gray"}, strong={(0, 0)}, dim={(1, 0)})
    return row(before, after, between="→", gap=56)


def _first(e_or_M):
    """M with the pivot of step 1 and the two entries it clears."""
    return matrix(e_or_M, fills={(0, 0): "blue", (1, 0): "orange", (2, 0): "orange"}, strong={(0, 0)})


def your_first_step(p, lang="en"):
    """M, with the pivot of the first step and the two entries it clears."""
    return _first(p["M"])


DONE_1 = [(0, 0), (0, 1), (0, 2), (1, 0), (2, 0)]  # what step 1 finished: row 1 and column 1


def _second(M1):
    """M_1 with row 1 and column 1 finished, the pivot of step 2 and the entry it clears."""
    return matrix(M1, fills={(1, 1): "blue", (2, 1): "orange", (1, 0): "gray", (2, 0): "gray"},
                  strong={(1, 1)}, dim=DONE_1)


def first_step(p, lang="en"):
    """M and M_1: two zeros made, and the corner of four numbers that is left (purple)."""
    e = _eliminate(p)
    after = matrix(e["M1"], fills={(0, 0): "blue", (1, 0): "gray", (2, 0): "gray"}, strong={(0, 0)},
                   dim={(1, 0), (2, 0)}, outline=((1, 1), (2, 2)))
    return row(_first(e["M"]), after, between="→", gap=56, captions=["$M$", "$M_1$"])


# ---- checkpoint 2

def your_second_step(p, lang="en"):
    """M_1 with row 1 and column 1 finished, the pivot of step 2 and the entry it clears."""
    return _second(_eliminate(p)["M1"])


def _upper(U, **kw):
    """U with its pivots on the diagonal and the zeros below it."""
    c = _cleared(BELOW)
    return matrix(U, fills={**{d: "blue" for d in DIAGONAL}, **c["fills"]}, strong=set(DIAGONAL), dim=c["dim"], **kw)


def whole_elimination(p, lang="en"):
    """M, M_1 and U in a row: each step clears the orange entries with the blue pivot; U ends with
    zeros below its diagonal and the three pivots on it."""
    e = _eliminate(p)
    return row(_first(e["M"]), _second(e["M1"]), _upper(e["U"]), between="→", gap=48,
               captions=["$M$", "$M_1$", "$U$"])


def on_a_line(p, lang="en"):
    """Your three points (framed close, so that a thin triangle still shows as a triangle), three points
    on a line, and the U those make: its last row is zero (red)."""
    src = [tuple(q) for q in p["src"]]
    x, y, s = fit(src, 220, high=50, low=12, clear=16)
    yours = Plane(x=x, y=y, scale=s, pad=20)
    yours.grid()
    yours.axes()
    _triangle(yours, src, "ink", ["1", "2", "3"])
    flat = Plane(x=(-1, 4), y=(-1, 6), scale=24, pad=20)
    flat.grid()
    flat.axes()
    flat.line(LINE[0], LINE[2], "light", width=1.2)
    for q in LINE:
        flat.point(q)
    span = flat.visible(LINE[0], LINE[2])
    for k, q in enumerate(LINE):
        flat.label(q, str(k + 1), "ink", **flat.place(q, str(k + 1), [span] + LINE))
    e = _eliminate({"M": [[x, y, 1] for x, y in LINE]})
    u = matrix(e["U"], fills={(0, 0): "blue", (1, 1): "blue", (1, 0): "gray"}, strong={(0, 0), (1, 1)},
               rows={2: "red"}, dim={(1, 0)})
    return row(yours, flat, u, gap=40)


# ---- checkpoint 3

def rhs_goes_along(p, lang="en"):
    """M with x' beside it, and U with z beside it: the right-hand side takes the same three steps.
    z is asked for on this page, so its entries are letters."""
    e = _eliminate(p)
    left = matrix([[*r, x] for r, x in zip(e["M"], p["xs"])], bar=3, cols={3: "green"})
    c = _cleared(BELOW)
    right = matrix([[*r, z] for r, z in zip(e["U"], ["z_1", "z_2", "z_3"])], bar=3, cols={3: "green"},
                   fills=c["fills"], dim=c["dim"])
    return row(left, right, between="→", gap=56)


def back_order(p, lang="en"):
    """U three times, with the unknowns over its columns: the row solved at each turn of back
    substitution is a gray band with its pivot blue; every other number is gray."""
    U = _eliminate(p)["U"]
    panels = []
    for i in (2, 1, 0):  # the row solved at this turn
        dim = [(r, j) for r in range(3) for j in range(3) if (r, j) != (i, i)]
        heads = [(name, "blue" if j == i else "gray" if j > i else "light") for j, name in enumerate("abc")]
        panels.append(matrix(U, rows={i: "gray"}, fills={(i, i): "blue"}, strong={(i, i)}, dim=dim, heads=heads))
    words = _words(lang)
    return row(*panels, gap=36, captions=[words["solve_c"], words["solve_b"], words["solve_a"]])


def left_behind(p, lang="en"):
    """For each match (a column), the x' it asks for, the x' your row of the map gives, and the x' of
    the row solved from U w = x' with the right-hand side left as it was: right for match 1 only (red
    where it misses; variants.py makes sure it misses matches 2 and 3)."""
    e = _eliminate(p)
    M, xs = e["M"], [Fraction(v) for v in p["xs"]]
    stale = _back(e["U"], xs)
    got = [sum(m * w for m, w in zip(r, stale)) for r in M]
    words = _words(lang)
    names = [(words["asked"], "ink"), (words["yours"], "green"), (words["behind"], "red")]
    left = 22 + max(len(t) for t, _ in names) * 6.4  # the row names are words, 12 px
    f = canvas(left + 3 * 52 + 12, 32 + 3 * 44 + 8)
    misses = [j for j in range(3) if got[j] != xs[j]]
    f.matrix([xs, xs, got], at=(left, 32), cell=(52, 44), heads=["1", "2", "3"], brackets=False,
             fills={(2, j): "red" for j in misses},
             colors={**{(1, j): "green" for j in range(3)}, **{(2, j): "red" for j in misses}})
    for i, (text, colour) in enumerate(names):
        f.note((left - 12, 32 + 44 * i + 22), text, colour, anchor="end")
    return f


# ---- checkpoint 4

def two_solves(p, lang="en"):
    """The shapes of the two triangular systems: L shaded on and below its diagonal, U on and above;
    the arrow beside each says where its substitution starts. No numbers: L is asked for on this page."""
    def shape(lower):
        cells = {(i, j): "gray" for i in range(3) for j in range(3) if (j <= i if lower else j >= i)}
        f = canvas(186, 152)
        x0, y0, x1, y1 = f.matrix([[""] * 3 for _ in range(3)], at=(14, 10), fills=cells, shade=0.4)
        top, bottom = (x1 + 22, y0 + 8), (x1 + 22, y1 - 8)
        f.arrow(*((top, bottom) if lower else (bottom, top)), "gray", width=1.6)
        return f
    words = _words(lang)
    return row(shape(True), shape(False), gap=48, captions=[words["forward"], words["back"]])


def lu_product(p, lang="en"):
    """L times U is M: the multipliers sit in L (orange) where U has the zeros they made; the pivots of
    U are blue."""
    e = _eliminate(p)
    L = matrix(e["L"], fills={c: "orange" for c in BELOW}, dim=ABOVE)
    return row(L, _upper(e["U"]), matrix(e["M"]), between=["·", "="], gap=40, captions=["$L$", "$U$", "$M$"])


def _ticks(scale):
    """A step for the numbers along the edges that keeps them about 24 pixels apart or more."""
    return next(t for t in (1, 2, 5, 10, 20, 50) if t * scale >= 24)


def your_warp(p, lang="en"):
    """Left: a patch of the grid around the starting triangle (its box plus one unit), lines of
    constant x teal and of constant y gray. Right: the same patch carried by the map, a parallelogram of
    cells, with the landing triangle on it. Each panel has its own scale."""
    A = [[float(v) for v in r] for r in _map(p)]
    src, dst = [tuple(q) for q in p["src"]], [tuple(q) for q in p["dst"]]
    x0, x1 = min(q[0] for q in src) - 1, max(q[0] for q in src) + 1
    y0, y1 = min(q[1] for q in src) - 1, max(q[1] for q in src) + 1
    step = 1 if max(x1 - x0, y1 - y0) <= 8 else 2  # at most about 8 lines per family
    patch = [((x, y0), (x, y1), TEAL) for x in range(x0, x1 + 1, step)]
    patch += [((x0, y), (x1, y), GRAYISH) for y in range(y0, y1 + 1, step)]
    if (x1 - x0) % step:
        patch.append(((x1, y0), (x1, y1), TEAL))
    if (y1 - y0) % step:
        patch.append(((x0, y1), (x1, y1), GRAYISH))
    box = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    panels = []
    for move, pts, colour, names in ((lambda q: q, src, "ink", ["1", "2", "3"]),
                                     (lambda q: _apply(A, q), dst, "green", ["1'", "2'", "3'"])):
        corners = [move(q) for q in box]
        x, y, s = fit(corners + pts, 280, high=34, low=2, clear=20)
        f = Plane(x=x, y=y, scale=s, pad=22)
        f.axes()
        f.numbers(_ticks(s))
        segs = [(move(a), move(b)) for a, b, _ in patch]
        for (a, b), (_, _, c) in zip(segs, patch):
            f.segment(a, b, c, width=1.1)
        f.polygon(corners, "ink", opacity=0, width=1.2)
        _triangle(f, pts, colour, names, avoid=segs)
        panels.append(f)
    words = _words(lang)
    return row(*panels, between="→", captions=[words["before"], words["after"]], gap=44)
