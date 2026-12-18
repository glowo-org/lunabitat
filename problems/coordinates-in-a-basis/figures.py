"""Figures of coordinates-in-a-basis (D-020).

One colour for one role on every page: blue is the first vector of a basis (b_1, l_1), orange the
second, teal the third; green is a point or a vector that is carried along (a board point, the pixel
q, the fourth lamp); red is a mistake; gray are guides. Photos are drawn in greys with their numbers,
since their data is brightness. Images are drawn with y down.

Briefs draw the givens only: the origin of the board, its steps and the pixel q, never the grid of
the board (the coordinates could be counted off it) and never a point a field asks for. The grid
and the walks come on the after pages. The worked examples use a board of their own (EX_*), whose
two steps no variant has.

The board has its origin at a pixel o and its coordinates are fractions: the grids and the walks are
draw.py's `sheet`, `lattice` and `walk` with `start=o`, and a part of a step is a shorter arrow.
"""
import math
from fractions import Fraction

from draw import Plane, Space, Widget, fit, matrix, row, tick_step

IMAGE = (24, 18)  # the image of the board, in pixels (variants.py keeps every pixel of a page inside it)
EX_O, EX_B1, EX_B2, EX_B3 = (12, 9), (2, 1), (-2, 2), (-2, 5)  # the example board, and b3 = b1 + 2 b2
EX_AT, EX_Q = (1, 2), (17, 10)  # its corner of the first example, and the pixel of the second, (2, -1/2)
EX_P1, EX_P2 = [[2, 4], [6, 3]], [[1, 3], [2, 4]]  # the two photos of checkpoint 3's example
FULL = 12  # the pixel value drawn as white (variants.py: no pixel of a page is brighter)


# ---- arithmetic, in fractions (the same steps as the pages; nothing is read from ref.py)

def _dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def _comb(coefficients, vectors, start=None):
    out = list(start) if start is not None else [0] * len(vectors[0])
    return [s + sum(c * v[k] for c, v in zip(coefficients, vectors)) for k, s in enumerate(out)]


def _solve2(u, v, w):
    """(x, y) with x u + y v = w."""
    det = u[0] * v[1] - u[1] * v[0]
    return [Fraction(w[0] * v[1] - w[1] * v[0], det), Fraction(u[0] * w[1] - u[1] * w[0], det)]


def _solve3(M, w):
    """The solution of M x = w, three equations and three unknowns."""
    A = [[Fraction(v) for v in r] + [Fraction(b)] for r, b in zip(M, w)]
    for k in range(3):
        i = next(i for i in range(k, 3) if A[i][k] != 0)
        A[k], A[i] = A[i], A[k]
        for i in range(k + 1, 3):
            l = A[i][k] / A[k][k]
            A[i] = [x - l * y for x, y in zip(A[i], A[k])]
    x = [Fraction(0)] * 3
    for k in (2, 1, 0):
        x[k] = (A[k][3] - sum(A[k][j] * x[j] for j in range(k + 1, 3))) / A[k][k]
    return x


def _board(p):
    """The board of a variant in fractions: o, b1, b2, the board point `at`, the way d = q - o and the
    coordinates c of q."""
    o, b1, b2, q = p["o"], p["b1"], p["b2"], p["q"]
    at = [Fraction(v) for v in p["at"]]  # whole numbers or halves: exact as floats
    d = [q[0] - o[0], q[1] - o[1]]
    return o, b1, b2, at, d, _solve2(b1, b2, d)


def _lamp(p):
    """Checkpoint 3 in fractions: the coordinates c, the fourth lamp and the fourth photo, whichever of
    the two the variant gives."""
    lamps, photos = p["lamps"], p["photos"]
    if p["light"] == "forward":
        lamp = p["target"]
        c = _solve3([[l[r] for l in lamps] for r in range(3)], lamp)
        photo = [[sum(c[i] * photos[i][r][s] for i in range(3)) for s in range(2)] for r in range(2)]
        photo = [[int(v) for v in r] for r in photo]
    else:
        photo = p["shot"]
        pixels = [(0, 0), (0, 1), (1, 0)]
        c = _solve3([[photos[i][r][s] for i in range(3)] for r, s in pixels], [photo[r][s] for r, s in pixels])
        lamp = [int(v) for v in _comb(c, lamps)]
    return c, lamp, photo


# ---- words and numbers

def _num(v) -> str:
    """A number for a label inside a figure: whole, or a/b."""
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def _times(n, name: str) -> str:
    """The label of n steps along `name`: b_1, -b_1, 3b_1, 5/2 b_1."""
    n = Fraction(n)
    if abs(n) == 1:
        return ("-" if n < 0 else "") + name
    return _num(n) + ("" if n.denominator == 1 else "\\,") + name


def _pair(v) -> str:
    return "(" + ", ".join(_dec(t) for t in v) + ")"


def _dec(v) -> str:
    """A whole number or a half as the pages write a board point or a pixel: 3, -0.5."""
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else f"{float(v):g}"


def _plain(v):
    v = Fraction(v)
    return int(v) if v.denominator == 1 else float(v)


def _tex(v):
    """A fraction as the pages show it: a whole number as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _br(v) -> str:
    """A number as a factor: a negative one in brackets."""
    return f"({_tex(v)})" if Fraction(v) < 0 else str(_tex(v))


def _column(v) -> str:
    return r"\begin{bmatrix} " + r" \\ ".join(str(_tex(t)) for t in v) + r" \end{bmatrix}"


def _combo(coefficients, names, lead: bool = False, decimal: bool = False) -> str:
    """LaTeX of c1 n1 + c2 n2 + ...: `3\\,b_1 - \\tfrac{1}{2}\\,b_2`; a coefficient 1 is left out and a
    term with 0 dropped. `lead`: a sign before the first term too (the sum goes on from something);
    `decimal`: halves as 0.5."""
    out = ""
    for c, name in zip(coefficients, names):
        c = Fraction(c)
        if c == 0:
            continue
        if out or lead:
            out += " - " if c < 0 else " + "
        elif c < 0:
            out += "-"
        size = (_dec(abs(c)) if decimal else str(_tex(abs(c))))
        out += ("" if abs(c) == 1 else size + r"\,") + name
    return out or "0"


def _products(us, vs) -> str:
    """`3 \\cdot 2 + (-1) \\cdot 5`: a sum of products written out."""
    return " + ".join(rf"{_br(u)} \cdot {_br(v)}" for u, v in zip(us, vs))


# ---- drawing helpers

def _image(grid: bool = True, scale: float = 18) -> Plane:
    """The image the board is seen in, y down: its pixel grid (not in a figure that draws the grid of
    the board), the two axes and the numbers along the edges."""
    f = Plane(x=(0, IMAGE[0]), y=(0, IMAGE[1]), y_down=True, scale=scale, pad=26)
    if grid:
        f.grid()
    f.axes()
    f.numbers(2)
    return f


def _frame(points, room: float = 380, high: float = 40) -> Plane:
    """A part of the image around the points, y down, as large as `room` allows: an after page looks
    at one walk, which may be short."""
    x, y, s = fit(points, room=room, high=high, low=14, clear=30)
    f = Plane(x, y, y_down=True, scale=s, pad=26)
    f.polygon([(x[0], y[0]), (x[1], y[0]), (x[1], y[1]), (x[0], y[1])], "light", opacity=0, width=1)  # its edge
    f.axes()
    f.numbers(tick_step(s))
    return f


def _cells(f: Plane, o, m1, m2, n: int = 2):
    """A board of 2n by 2n squares around its marked corner o, every other square shaded; m1 and m2
    are one step along it and one step across it."""
    to = lambda i, j: (o[0] + i * m1[0] + j * m2[0], o[1] + i * m1[1] + j * m2[1])
    for i in range(-n, n):
        for j in range(-n, n):
            if (i + j) % 2 == 0:
                f.polygon([to(i, j), to(i + 1, j), to(i + 1, j + 1), to(i, j + 1)], "gray", opacity=0.16, stroke=False)
    f.lattice(m1, m2, (-n, n), (-n, n), start=o, color="gray")


def _stops(start, runs):
    """The corners of the walk `Plane.walk(runs, start=start)` draws, for frames and for `place`."""
    out = [tuple(float(s) for s in start)]
    for n, v, *_ in runs:
        out.append(tuple(s + float(n) * t for s, t in zip(out[-1], v)))
    return out


def _tip(o, v):
    return (o[0] + v[0], o[1] + v[1])


# ---- the overview and the example board

def _example_image(scale: float = 18) -> Plane:
    """The example board in the image: its squares, its marked corner and its two steps."""
    f = _image(grid=False, scale=scale)
    _cells(f, EX_O, EX_B1, EX_B2)
    return f


def two_grids(p):
    """The overview: the example board seen from the front, and its corners in the image; the corner
    (1, 2) and the walk to it on both."""
    board = Plane(x=(-2.6, 2.6), y=(-2.6, 2.6), y_down=True, scale=34, pad=20)
    _cells(board, (0, 0), (1, 0), (0, 1))
    board.walk([(EX_AT[0], (1, 0), "blue", ""), (EX_AT[1], (0, 1), "orange", "")], width=2.4)
    board.point((0, 0), color="ink", r=4.5)
    board.point(EX_AT, color="green", r=4.5)
    image = _example_image(scale=15)
    end = image.walk([(EX_AT[0], EX_B1, "blue", ""), (EX_AT[1], EX_B2, "orange", "")], width=2.4, start=EX_O)
    image.point(EX_O, color="ink", r=4.5)
    image.point(end, color="green", r=4.5)
    return row(board, image, between="→", gap=44)


def example_board(p):
    """Checkpoint 1: the example board with its names, the walk to the corner (1, 2), and the pixel q
    of the second example."""
    f = _example_image()
    runs = [(EX_AT[0], EX_B1, "blue", "b_1"), (EX_AT[1], EX_B2, "orange", "2b_2")]
    f.walk(runs, width=2.4, avoid=[EX_O, EX_Q], start=EX_O)
    stops = _stops(EX_O, runs)
    paths = list(zip(stops, stops[1:]))
    f.point(EX_O, color="ink", r=4.5)
    f.label(EX_O, "o", "ink", **f.place(EX_O, "o", paths))
    f.point(stops[-1], color="green", r=4.5)
    f.label(stops[-1], "(1, 2)", "green", **f.place(stops[-1], "(1, 2)", paths))
    f.point(EX_Q, color="green", r=4.5)
    f.label(EX_Q, "q", "green", **f.place(EX_Q, "q", paths))
    return f


def example_loop(p):
    """Checkpoint 2: on the example board, b1 + 2 b2 - b3 is a walk back to o. The names are placed by
    hand: the three runs close a thin triangle."""
    f = _example_image()
    f.walk([(1, EX_B1, "blue", ""), (2, EX_B2, "orange", ""), (-1, EX_B3, "teal", "")], width=2.4, start=EX_O)
    f.point(EX_O, color="ink", r=4.5)
    f.label(EX_O, "o", "ink", offset=(-14, -8))
    f.label((EX_O[0] + 1, EX_O[1] + 0.5), "b_1", "blue", offset=(8, -12))
    f.label((EX_O[0] + 0, EX_O[1] + 3), "2b_2", "orange", offset=(22, 8))
    f.label((EX_O[0] - 1, EX_O[1] + 2.5), "-b_3", "teal", offset=(-24, 0))
    return f


# ---- checkpoints 1 and 2: the board of the variant

def _givens(p, third: bool) -> Plane:
    """What a brief tells: the origin, the steps as arrows from it, and the pixel q, on the pixel grid."""
    o, q = p["o"], p["q"]
    steps = [(p["b1"], "blue", "b_1"), (p["b2"], "orange", "b_2")] + ([(p["b3"], "teal", "b_3")] if third else [])
    f = _image()
    arrows = [(o, _tip(o, v)) for v, _, _ in steps]
    for v, colour, _ in steps:
        f.vector(v, colour, start=o, width=2.6)
    f.point(o, color="ink", r=4.5)
    f.point(q, color="green", r=4.5)
    for v, colour, name in steps:
        f.label(_tip(o, v), name, colour, **f.place(_tip(o, v), name, arrows + [q]))
    f.label(o, "o", "ink", **f.place(o, "o", arrows + [q]))
    f.label(q, "q", "green", **f.place(q, "q", arrows))
    return f


def your_board(p):
    """Checkpoint 1's brief: o, b1, b2 and q. Neither the grid of the board nor the asked pixel."""
    return _givens(p, third=False)


def your_three(p):
    """Checkpoint 2's brief: the same with the third step."""
    return _givens(p, third=True)


def _walk_figure(p, runs, end_label, room: float = 380, extra=()):
    """The grid of the variant's board around one walk from o, and the walk; its end is a green point."""
    o, b1, b2 = p["o"], p["b1"], p["b2"]
    stops = _stops(o, runs)
    f = _frame([o, _tip(o, b1), _tip(o, b2), *stops, *extra], room=room)
    f.sheet(b1, b2, start=o, opacity=0.3)
    f.walk(runs, width=2.0, avoid=[o], start=o)
    paths = list(zip(stops, stops[1:]))
    f.point(o, color="ink", r=4.5)
    f.label(o, "o", "ink", **f.place(o, "o", paths))
    if end_label:
        f.point(stops[-1], color="green", r=4.5)
        f.label(stops[-1], end_label, "green", **f.place(stops[-1], end_label, paths + [o]))
    return f


def your_walk(p):
    """After checkpoint 1: the walk from o to the board point `at`, and the pixel where it ends."""
    o, b1, b2, at, d, c = _board(p)
    pixel = _comb(at, [b1, b2], o)
    return _walk_figure(p, [(at[0], b1, "blue", _times(at[0], "b_1")), (at[1], b2, "orange", _times(at[1], "b_2"))],
                        _pair(pixel))


def your_address(p):
    """After checkpoint 1: the walk to q, c1 steps along b1 and c2 along b2."""
    o, b1, b2, at, d, c = _board(p)
    return _walk_figure(p, [(c[0], b1, "blue", _times(c[0], "b_1")), (c[1], b2, "orange", _times(c[1], "b_2"))], "q")


def slide_or_drop(p):
    """After checkpoint 1: on the line of b1 through o, where sliding q along b2 ends (c1 steps: the
    coordinate) and where the perpendicular from q ends (s1 steps: the projection)."""
    o, b1, b2, at, d, c = _board(p)
    q = p["q"]
    s1 = Fraction(_dot(b1, d), _dot(b1, b1))
    slide = (o[0] + float(c[0]) * b1[0], o[1] + float(c[0]) * b1[1])
    foot = (o[0] + float(s1) * b1[0], o[1] + float(s1) * b1[1])
    f = _frame([o, _tip(o, b1), _tip(o, b2), q, slide, foot], room=380, high=34)
    line = f.visible(o, _tip(o, b1))
    f.line(o, _tip(o, b1), "gray", width=1.2)
    k = -40
    while k <= 40:  # a dot at every whole step along the line
        at_k = (o[0] + k * b1[0], o[1] + k * b1[1])
        if f.x0 <= at_k[0] <= f.x1 and f.y0 <= at_k[1] <= f.y1:
            f.point(at_k, color="gray", r=2.4)
        k += 1
    f.vector(b1, "blue", start=o, width=2.6).vector(b2, "orange", start=o, width=2.6)
    f.segment(q, slide, "green", width=1.8, dashed=True)
    f.segment(q, foot, "red", width=1.8, dashed=True)
    f.right_angle(foot, q, o, color="red")  # variants.py: the foot is neither q nor o
    f.point(o, color="ink", r=4.5)
    f.point(q, color="green", r=4.5)
    f.point(slide, color="green", r=4)
    f.point(foot, color="red", r=4)
    taken = [line, (o, _tip(o, b2)), (q, slide), (q, foot), o, q, slide, foot]
    c_text, s_text = "c_1", "s_1"  # their values are in the text: a long label finds no free spot here
    f.label(slide, c_text, "green", **f.place(slide, c_text, taken))
    f.label(foot, s_text, "red", **f.place(foot, s_text, taken))
    f.label(q, "q", "green", **f.place(q, "q", taken))
    f.label(o, "o", "ink", **f.place(o, "o", taken))
    f.label(_tip(o, b2), "b_2", "orange", **f.place(_tip(o, b2), "b_2", taken))
    f.label(_tip(o, b1), "b_1", "blue", **f.place(_tip(o, b1), "b_1", taken))
    return f


def _carried(p):
    """The point the widget of checkpoint 1 carries along: q when it fits a view sized for b1 and b2,
    otherwise a, a short walk with the signs of q's coordinates. And the reach of the view."""
    o, b1, b2, at, d, c = _board(p)
    sign = lambda n: 1 if n > 0 else -1
    reach = max(6, max(abs(t) for t in b1 + b2) + 2)
    if max(abs(t) for t in d) <= reach - 1:
        return c, "q", reach
    for a in ((2 * sign(c[0]), sign(c[1])), (sign(c[0]), 2 * sign(c[1])), (sign(c[0]), sign(c[1]))):
        if max(abs(t) for t in _comb(a, [b1, b2])) <= reach - 1:
            return [Fraction(v) for v in a], "a", reach
    a = (sign(c[0]), sign(c[1]))
    return [Fraction(v) for v in a], "a", max(abs(t) for t in _comb(a, [b1, b2])) + 1


def drag_the_board(p):
    """After checkpoint 1: b1 and b2 to drag, with the grid of the board; a point keeps its board
    coordinates. The origin of the board is the centre of the view."""
    b1, b2 = p["b1"], p["b2"]
    c, name, reach = _carried(p)
    at = [float(v) for v in _comb(c, [b1, b2])]
    f = Plane(x=(-reach, reach), y=(-reach, reach), y_down=True, scale=170 / reach, pad=2)
    f.grid()
    f.sheet(b1, b2, opacity=0.28)
    f.axes()
    f.vector(b1, "blue", width=2.6).vector(b2, "orange", width=2.6)
    f.point(at, name, "green")
    arrows = [((0, 0), b1), ((0, 0), b2), at]
    f.label(b1, "b_1", "blue", **f.place(b1, "b_1", arrows))
    f.label(b2, "b_2", "orange", **f.place(b2, "b_2", arrows))
    return Widget("linear-map", {"matrix": [[b1[0], b2[0]], [b1[1], b2[1]]], "range": reach, "snap": 1, "y_down": True,
                                 "flip": False, "points": [{"at": [float(v) for v in c], "label": name}],
                                 "names": ["b_1", "b_2"], "readout": ["matrix"]}, f)


def your_loop(p):
    """After checkpoint 2: alpha b1 + beta b2 - b3, a walk back to o."""
    o, b1, b2, at, d, c = _board(p)
    b3 = p["b3"]
    dep = _solve2(b1, b2, b3)
    return _walk_figure(p, [(dep[0], b1, "blue", _times(dep[0], "b_1")), (dep[1], b2, "orange", _times(dep[1], "b_2")),
                            (-1, b3, "teal", "-b_3")], None)


def two_recipes(p):
    """After checkpoint 2: two walks from o to q in one frame, the coordinates of checkpoint 1 and the
    recipe with t steps along b3 (those first, so that the two walks part at o)."""
    o, b1, b2, at, d, c = _board(p)
    b3, t = p["b3"], p["t"]
    dep = _solve2(b1, b2, b3)
    r = [c[0] - t * dep[0], c[1] - t * dep[1]]
    old = [(c[0], b1, "blue", _times(c[0], "b_1")), (c[1], b2, "orange", _times(c[1], "b_2"))]
    new = [(t, b3, "teal", _times(t, "b_3")), (r[0], b1, "blue", _times(r[0], "b_1")),
           (r[1], b2, "orange", _times(r[1], "b_2"))]
    every = _stops(o, old) + _stops(o, new)
    return row(_walk_figure(p, old, "q", room=250, extra=every), _walk_figure(p, new, "q", room=250, extra=every),
               gap=30)


# ---- checkpoint 3: lamps and photos

def _photo(values, size: float = 46) -> Plane:
    """A photo of two rows of two pixels as grey squares with their numbers. The greys run from a middle
    grey (0) to white (FULL), not from black: a number stays readable on its pixel."""
    fills = {}
    for i, r in enumerate(values):
        for j, v in enumerate(r):
            level = round(105 + 150 * min(1.0, max(0.0, float(v) / FULL)))
            fills[(i, j)] = f"rgb({level},{level},{level})"
    return matrix(values, cell=size, fills=fills, shade=1.0, brackets=False)


def example_relight(p):
    """Checkpoint 3's brief: two photos and the photo 2 P1 - P2 of the lamp 2 l1 - l2."""
    out = [[2 * a - b for a, b in zip(r1, r2)] for r1, r2 in zip(EX_P1, EX_P2)]
    return row(_photo(EX_P1), _photo(EX_P2), _photo(out), captions=["$P_1$", "$P_2$", "$2P_1 - P_2$"], gap=40)


def your_photos(p):
    """Checkpoint 3's brief: the three photos, and the fourth when the variant gives it."""
    photos = [_photo(P) for P in p["photos"]]
    captions = ["$P_1$", "$P_2$", "$P_3$"]
    if p["light"] == "reverse":
        photos.append(_photo(p["shot"]))
        captions.append("$P$")
    return row(*photos, captions=captions, gap=40)


def relit(p):
    """After checkpoint 3: c1 P1 + c2 P2 + c3 P3 = the fourth photo."""
    c, lamp, photo = _lamp(p)
    captions = [("$(" + _num(v) + ") \\cdot P_" + str(k + 1) + "$") if v < 0 else ("$" + _num(v) + " \\cdot P_" + str(k + 1) + "$")
                for k, v in enumerate(c)]
    return row(*[_photo(P) for P in p["photos"]], _photo(photo), captions=captions + [""], between=["+", "+", "="],
               gap=40)


def _table(points, vectors, room: float = 440) -> Space:
    """Space over the table (z = 0), framed to the points and seen so that `vectors` stand apart."""
    # from well above, so that where a lamp stands over the table shows, and from any side but never
    # along the x or the y axis (the table would be seen edge-on); no arrow along an axis, either half
    turns = [t for t in range(-180, 180, 5) if 20 <= t % 90 <= 70]
    turn, tilt = Space.best_view(vectors, turns=turns, tilts=(22, 28, 34, 40), axis_lines=True)
    box = [(min(0, math.floor(min(q[i] for q in points))), max(1, math.ceil(max(q[i] for q in points))))
           for i in range(3)]
    box = [(lo - 0.5, hi + 0.8) for lo, hi in box[:2]] + [(0, box[2][1] + 0.8)]
    probe = Space(*box, turn=turn, tilt=tilt, scale=1, pad=0)
    f = Space(*box, turn=turn, tilt=tilt, scale=min(60.0, room / max(probe.width, probe.height)), pad=26)
    f.floor(color="#dfe3e8")
    f.axes()
    return f


def _lamps(p, fourth: bool) -> Space:
    """The three lamps as arrows from the object, each with a dashed line down to the table, and with
    `fourth` the fourth lamp."""
    lamps = [tuple(l) for l in p["lamps"]]
    shown = [(lamps[0], "blue", "l_1"), (lamps[1], "orange", "l_2"), (lamps[2], "teal", "l_3")]
    if fourth:
        shown.append((tuple(_lamp(p)[1]), "green", "l"))
    f = _table([v for v, _, _ in shown], [v for v, _, _ in shown])
    lines = [((0, 0, 0), v) for v, _, _ in shown] + [(v, (v[0], v[1], 0)) for v, _, _ in shown]
    for v, colour, _ in shown:  # variants.py: no lamp is straight above the object, so each has its dashed line
        f.drop(v, color="gray", axes=False)
        f.point((v[0], v[1], 0), color="gray", r=2.2)
    for v, colour, _ in shown:
        f.vector(v, colour, width=2.6)
    f.point((0, 0, 0), color="ink", r=4.5)
    for v, colour, name in shown:
        f.label(v, name, colour, **f.place(v, name, lines, axes=True))
    return f


def your_lamps(p):
    """Checkpoint 3's brief: the three lamps, and the fourth when the variant gives it."""
    return _lamps(p, p["light"] == "forward")


def found_lamp(p):
    """After checkpoint 3, when the variant asked for the lamp: the three lamps and the fourth one."""
    return _lamps(p, True)


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def _equation(coefficients, names, right) -> str:
    return _combo(coefficients, names).replace(r"\,", "") + f" = {_tex(right)}"


def show(p, lang="en"):
    """What the after pages (and the briefs of later checkpoints, which restate what an earlier one
    found) say in numbers: `k1`, `k2` and `k3`, one per checkpoint."""
    o, b1, b2, at, d, c = _board(p)
    q, b3, t = p["q"], p["b3"], p["t"]
    pixel = _comb(at, [b1, b2], o)
    dots = [_dot(b1, d), _dot(b2, d)]
    carried, name, _ = _carried(p)
    k1 = {
        "pixel": [_plain(v) for v in pixel],
        "walk": _combo(at, [_column(b1), _column(b2)], lead=True, decimal=True),
        "d": d,
        "eq_x": _equation([b1[0], b2[0]], ["c_1", "c_2"], d[0]),
        "eq_y": _equation([b1[1], b2[1]], ["c_1", "c_2"], d[1]),
        "c": [_tex(v) for v in c],
        "s": [_tex(Fraction(dots[0], _dot(b1, b1))), _tex(Fraction(dots[1], _dot(b2, b2)))],
        "dots": dots,
        "split": rf"{_br(c[0])} \cdot {_dot(b1, b1)} + {_br(c[1])} \cdot {_br(_dot(b1, b2))}",
        "b12": _dot(b1, b2),
        "carried": name, "carried_c": [_tex(v) for v in carried],
    }

    dep = _solve2(b1, b2, b3)
    r = [c[0] - t * dep[0], c[1] - t * dep[1]]
    in13 = _solve2(b1, b3, d)
    in23 = _solve2(b2, b3, d)
    k2 = {
        "eq_x": _equation([b1[0], b2[0]], [r"\alpha", r"\beta"], b3[0]),
        "eq_y": _equation([b1[1], b2[1]], [r"\alpha", r"\beta"], b3[1]),
        "dep": [_tex(v) for v in dep],
        "loop": _combo([dep[0], dep[1], -1], ["b_1", "b_2", "b_3"]),
        "parts": any(v.denominator > 1 for v in dep),  # the loop's picture has arrows shorter than a step
        "t": _br(t),
        "t_term": ("- " if t < 0 else "+ ") + ("" if abs(t) == 1 else rf"{abs(t)}\,") + "b_3",
        "r_work": [rf"{_tex(c[k])} - {_br(t)} \cdot {_br(dep[k])}" for k in (0, 1)],
        "recipe": [_tex(r[0]), _tex(r[1]), t],
        "base": [_tex(c[0]), _tex(c[1]), 0],
        "null": [_tex(-dep[0]), _tex(-dep[1]), 1],
        "in12": _combo(c, ["b_1", "b_2"]), "in13": _combo(in13, ["b_1", "b_3"]), "in23": _combo(in23, ["b_2", "b_3"]),
        "plus_end": [q[0] + 2 * t * b3[0], q[1] + 2 * t * b3[1]],
        "same_end": [q[0] + t * b3[0], q[1] + t * b3[1]],
    }

    lc, lamp, photo = _lamp(p)
    lamps, photos, scene = p["lamps"], p["photos"], p["scene"]
    flat = lambda P: [P[0][0], P[0][1], P[1][0], P[1][1]]
    if p["light"] == "forward":
        basis, goal, names = lamps, lamp, r"l_1 \cdot l,\ l_2 \cdot l,\ l_3 \cdot l"
    else:
        basis, goal, names = [flat(P) for P in photos], flat(photo), r"P_1 \cdot P,\ P_2 \cdot P,\ P_3 \cdot P"
    k3 = {
        "L": [[l[r] for l in lamps] for r in range(3)],
        "c": [_tex(v) for v in lc],
        "lamp": lamp, "photo": photo,
        "combo_lamps": _combo(lc, [_column(l) for l in lamps]),
        "combo_photos": _combo(lc, ["P_1", "P_2", "P_3"]),
        "first_pixel": _products(lc, [P[0][0] for P in photos]),
        "eqs": [_combo([P[r][s] for P in photos], ["c_1", "c_2", "c_3"]).replace(r"\,", "") + f" &= {photo[r][s]}"
                for r, s in ((0, 0), (0, 1), (1, 0))],
        "fourth": _products(lc, [P[1][1] for P in photos]),
        "scene": r" \qquad ".join(_column(m) for m in scene),
        "check": _products(scene[0], lamp) + f" = {_dot(scene[0], lamp)}",
        "dot_names": names, "dots": [_dot(v, goal) for v in basis],
    }
    if p["light"] == "forward":
        k3["standard_combo"] = _combo(lamp, ["P_1", "P_2", "P_3"])
        k3["standard"] = [[sum(lamp[i] * photos[i][r][s] for i in range(3)) for s in range(2)] for r in range(2)]
    return {"k1": k1, "k2": k2, "k3": k3}
