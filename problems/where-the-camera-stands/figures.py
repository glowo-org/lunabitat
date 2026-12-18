"""Figures of where-the-camera-stands (D-020).

One colour for one role on every page: blue is the first vector of a basis or the first axis of a
frame (u_1, m_1, r_1, the x axis; camera 1), orange the second (camera 2), teal the third; green is
a point or a direction that is carried from one frame to the other (q, d, P); purple is something
derived (the line between two cameras); red is a mistake or the candidate that is not taken; gray
are guides, and the axes of the frame a picture is drawn in. Patches of pixels are drawn in greys
with their numbers, since their data is brightness.

A scene of space is drawn in the coordinates of one frame, whose axes are gray; the other frame
stands in it with coloured axes. A camera is the pyramid of what it sees: the camera is at the tip
and looks towards the base, and the small triangle marks the top of the image.

Briefs draw the givens only: never the missing entries of checkpoint 1, never the scene in the
frame a field of checkpoint 2 asks for, never a coordinate of the patch.
"""
import math
from fractions import Fraction

from draw import Plane, Space, canvas, matrix, row

# fixed example numbers, none of them a variant's (variants.py keeps them out)
EX_Q = ((0.8, 0.6), (-0.6, 0.8))      # the exact rotation of the overview and of checkpoint 1's example
EX_SLANTED = ((1.0, 0.0), (0.6, 0.8))  # the overview's pair of unit vectors that are not at a right angle
EX_C = (2, 1)                          # the coordinates of q in both pictures of the overview
PLAN_R = ((0.8, 0.6), (-0.6, 0.8))     # checkpoint 2's floor plan: the rows are the camera's axes
PLAN_C = (5, 0)                        # where its camera stands; so t = -R C = (-4, 3)
EX_PATCH = [[9, 3], [4, 2]]            # checkpoint 4's worked example: coordinates 9, 4, 3, 2
FULL = 14                              # the pixel value drawn as white (variants.py: no pixel is brighter)

HALF = Fraction(1, 2)
SIGNS = [[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]]  # flat, left-right, top-bottom, checker
PATTERNS = [[HALF * s for s in signs] for signs in SIGNS]
AXIS_COLOURS = ("blue", "orange", "teal")

WORDS = {
    "en": {
        "place": ["top", "middle", "bottom"],
        "patterns": ["flat", "left–right", "top–bottom", "checker"],
        "means": ["each column holds the mean of its two pixels", "each row holds the mean of its two pixels",
                  "each diagonal holds the mean of its two pixels"],
        "lost": ["the difference between the two columns is still there, and everything else is gone",
                 "the difference between the two rows is still there, and everything else is gone",
                 "the difference between the two diagonals is still there, and everything else is gone"],
        "slanted": "not at a right angle", "square": "at a right angle",
        "camera1": "camera 1", "camera2": "camera 2",
        "patch": "your patch", "built": "built from two", "left_out": "left out",
        "ground": "ground",
    },
    "vi": {
        "place": ["trên cùng", "ở giữa", "dưới cùng"],
        "patterns": ["phẳng", "trái–phải", "trên–dưới", "bàn cờ"],
        "means": ["mỗi cột chứa trung bình của hai điểm ảnh của nó", "mỗi hàng chứa trung bình của hai điểm ảnh của nó",
                  "mỗi đường chéo chứa trung bình của hai điểm ảnh của nó"],
        "lost": ["hiệu giữa hai cột vẫn còn, và mọi thứ khác đã mất",
                 "hiệu giữa hai hàng vẫn còn, và mọi thứ khác đã mất",
                 "hiệu giữa hai đường chéo vẫn còn, và mọi thứ khác đã mất"],
        "slanted": "không vuông góc", "square": "vuông góc",
        "camera1": "máy ảnh 1", "camera2": "máy ảnh 2",
        "patch": "mảnh ảnh của bạn", "built": "dựng từ hai", "left_out": "phần bỏ đi",
        "ground": "mặt đất",
    },
}


# ---- arithmetic, in fractions (the same steps as the pages; nothing is read from ref.py)

def _dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _apply(A, v):
    return [_dot(r, v) for r in A]


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _T(A):
    return [list(r) for r in zip(*A)]


def _add(u, v):
    return [a + b for a, b in zip(u, v)]


def _sub(u, v):
    return [a - b for a, b in zip(u, v)]


def _ints(v):
    return [_ints(r) for r in v] if isinstance(v, (list, tuple)) else int(v)


def _nums(v):
    """Whole numbers as ints and halves as floats (2.5), for a patch of pixels."""
    if isinstance(v, (list, tuple)):
        return [_nums(r) for r in v]
    return int(v) if Fraction(v).denominator == 1 else float(v)


def _frame(p):
    """Checkpoint 1 in whole numbers: M in tenths and M^T M in hundredths; the numerators of the three
    columns of the rotation (over den) and the numerator of the missing entry."""
    f = p["frame"]
    M = [[round(v * 10) for v in r] for r in f["M"]]
    G = _mul(_T(M), M)
    r1, h = f["r1"], f["hole"]
    r2 = list(f["r2"])
    known = sum(r1[k] * r2[k] for k in range(3) if k != h)
    r2[h] = -known // r1[h]
    r3 = [v // f["den"] for v in _cross(r1, r2)]
    return M, G, r1, r2, r3


def _pose(p):
    """Checkpoint 2: the numerators N of the matrix of the pose, its v and d, and the two answers."""
    pose = p["pose"]
    N, den, v, d = pose["N"], pose["den"], pose["v"], pose["d"]
    Nt = _T(N)
    origin = [-x // den for x in _apply(Nt, v)]
    ray = [x // den for x in _apply(Nt, d)]
    return N, den, v, d, origin, ray


def _pair(p):
    """Checkpoint 3 in fractions: R1, t1, R2, t2, X1, the rotation R12 and the point X2."""
    pair = p["pair"]
    slanted = [[Fraction(x, pair["den"]) for x in r] for r in pair["N"]]
    R1, R2 = (pair["S"], slanted) if pair["aligned"] == 1 else (slanted, pair["S"])
    R12 = _mul(R2, _T(R1))
    X2 = _add(_apply(R12, _sub(pair["X1"], pair["t1"])), pair["t2"])
    return R1, pair["t1"], R2, pair["t2"], pair["X1"], R12, X2


def _patch(p):
    """Checkpoint 4: the pixels in reading order, the four coordinates, the patterns from the
    coordinate of largest size to the smallest, the patch built from the first two and what is left out."""
    x = [v for r in p["patch"]["x"] for v in r]
    c = [int(_dot(h, x)) for h in PATTERNS]
    order = sorted(range(4), key=lambda k: -abs(c[k]))
    built = [sum(c[k] * PATTERNS[k][n] for k in order[:2]) for n in range(4)]
    return x, c, order, built, [a - b for a, b in zip(x, built)]


# ---- words and numbers

def _tex(v):
    """A fraction as the pages show it: a whole number as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _texs(v):
    return [_texs(r) for r in v] if isinstance(v, (list, tuple)) else _tex(v)


def _dec(v, digits: int = 2) -> str:
    """A number of tenths or hundredths as a decimal, as short as it can be: 1.17, -0.6, 1."""
    text = f"{float(v):.{digits}f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def _br(text) -> str:
    """A number as a factor in a product: a negative one in brackets."""
    return f"({text})" if str(text).startswith("-") else str(text)


def _products(us, vs) -> str:
    """`3 \\cdot 2 + (-1) \\cdot 5`: a sum of products written out."""
    return " + ".join(rf"{_br(u)} \cdot {_br(v)}" for u, v in zip(us, vs))


def _squares(vs) -> str:
    return " + ".join(f"{_br(v)}^2" for v in vs)


def _signed_sum(signs, vs) -> str:
    """`1 - 14 + 3 - 10`: the numbers with the signs of a pattern."""
    out = ""
    for s, v in zip(signs, vs):
        out += (" - " if s < 0 else " + ") + str(v) if out else ("-" if s < 0 else "") + str(v)
    return out


def _combo(coefficients, names) -> str:
    """LaTeX of c1 n1 + c2 n2 + ...; a coefficient 1 is left out, a zero term too."""
    out = ""
    for c, name in zip(coefficients, names):
        c = Fraction(c)
        if c == 0:
            continue
        size = "" if abs(c) == 1 else str(_tex(abs(c))) + r"\,"
        out += ((" - " if c < 0 else " + ") + size + name) if out else (("-" if c < 0 else "") + size + name)
    return out or "0"


def _bm(rows) -> str:
    return r"\begin{bmatrix} " + r" \\ ".join(" & ".join(str(v) for v in r) for r in rows) + r" \end{bmatrix}"


def _over(N, den: int, frac: str = "frac") -> str:
    """The matrix N / den as LaTeX: one fraction before a matrix of whole numbers."""
    return rf"\{frac}{{1}}{{{den}}} " + _bm(N)


def _root(n: int) -> str:
    """The square root of a whole number in LaTeX: a whole number when it is one."""
    r = math.isqrt(n)
    return str(r) if r * r == n else rf"\sqrt{{{n}}}"


def _root_simplified(n: int) -> str:
    """The square root of a whole number with its square factor taken out as well: \\sqrt{20} = 2\\sqrt{5}."""
    k = max(j for j in range(1, math.isqrt(n) + 1) if n % (j * j) == 0)
    if k == 1 or k * k == n:
        return _root(n)
    return rf"\sqrt{{{n}}} = {k}\sqrt{{{n // (k * k)}}}"


def _minus(text) -> str:
    return str(text).replace("-", "−")


# ---- the plane: bases, circles

def _basis_panel(u1, u2, good: bool, x, y):
    """A pair of unit vectors, the point q = 2 u1 + u2 with the way to it, and the lines dropped from q
    at right angles onto the two directions: where they land, and the number they land at."""
    f = Plane(x, y, scale=66, pad=16)
    q = (EX_C[0] * u1[0] + EX_C[1] * u2[0], EX_C[0] * u1[1] + EX_C[1] * u2[1])
    for u in (u1, u2):
        f.line((0, 0), u, "light", width=1.1)
        for k in range(-3, 6):  # a dot at every whole step, as far as the frame goes
            if x[0] + 0.1 <= k * u[0] <= x[1] - 0.1 and y[0] + 0.1 <= k * u[1] <= y[1] - 0.1:
                f.point((k * u[0], k * u[1]), color="gray", r=1.7)
    corner = (EX_C[0] * u1[0], EX_C[0] * u1[1])
    f.segment((0, 0), corner, "blue", width=1.3)
    f.segment(corner, q, "orange", width=1.3)
    f.vector(u1, "blue", width=2.8)
    f.vector(u2, "orange", width=2.8)
    colour = "green" if good else "red"
    lines = [((0, 0), tuple(3 * t for t in u1)), ((0, 0), tuple(3 * t for t in u2)), (corner, q)]
    feet = []
    for u in (u1, u2):
        s = q[0] * u[0] + q[1] * u[1]
        foot = (s * u[0], s * u[1])
        feet.append((foot, s))
        f.segment(q, foot, colour, width=1.4, dashed=True)
        f.right_angle(foot, q, (0, 0), colour, size=7)
        lines.append((q, foot))
    f.point(q, color="ink")
    f.label(q, "q", "ink", **f.place(q, "q", lines))
    f.label(u1, "u_1", "blue", **f.place(u1, "u_1", lines + [foot for foot, _ in feet]))
    f.label(u2, "u_2", "orange", **f.place(u2, "u_2", lines + [foot for foot, _ in feet]))
    for foot, s in feet:
        f.point(foot, color=colour, hollow=True, r=4)
        text = _dec(s, 1)
        f.label(foot, text, colour, **f.place(foot, text, lines, dist=12))
    f.point((0, 0), color="gray", r=3)
    return f


def dots_hit_or_miss(p, lang="en"):
    """The overview: dot products as coordinates, on a pair of unit vectors that is not at a right
    angle (they miss) and on one that is (they hit)."""
    w = WORDS[lang]
    left = _basis_panel(*EX_SLANTED, False, (-0.6, 3.4), (-0.6, 2.4))
    right = _basis_panel(*EX_Q, True, (-1.4, 2.6), (-0.6, 2.4))
    return row(left, right, captions=[w["slanted"], w["square"]], gap=40)


def _circle(columns, names, read=None):
    """Two vectors of the plane from the origin, with the circle of radius 1. `read` (two lengths and
    an angle, as texts) writes each length beside its arrow and the angle at the origin."""
    f = Plane((-1.4, 1.4), (-1.4, 1.4), scale=96, pad=14)
    f.axes()
    f.turn_arrow((0, 0), 1, 0, 360, color="gray", width=1.1, head=False)
    circle = Plane.arc_segments((0, 0), 1, 0, 360)
    for at, text, off in (((1, 0), "1", (9, 13)), ((0, 1), "1", (-10, -9)), ((-1, 0), "−1", (-12, 13)), ((0, -1), "−1", (-12, 12))):
        f.note(at, text, offset=off)
    a, b = columns
    arrows = [((0, 0), a), ((0, 0), b)]
    if read:
        f.angle((0, 0), a, b, "purple", radius=30)
    else:
        same = abs(a[0] * b[0] + a[1] * b[1]) < 1e-9
        if same:
            f.right_angle((0, 0), a, b)
    f.vector(a, "blue", width=2.8)
    f.vector(b, "orange", width=2.8)
    if read:  # the names straight past the tips: the lengths stand beside the arrows
        for v, name, colour in ((a, names[0], "blue"), (b, names[1], "orange")):
            size = math.hypot(*v)
            f.label(v, name, colour, offset=(17 * v[0] / size, -15 * v[1] / size))
    else:
        f.label(a, names[0], "blue", **f.place(a, names[0], arrows + circle))
        f.label(b, names[1], "orange", **f.place(b, names[1], arrows + circle))
    if read:
        scale = 96.0  # pixels to a unit, as the frame above

        def clear(x, y, text):
            """Whether a label centred x, y pixels from the origin (y up) keeps off both axes."""
            return abs(y) > 10 and abs(x) > 3.6 * len(text) + 5

        for v, other, text, colour in ((a, b, read[0], "blue"), (b, a, read[1], "orange")):
            size = math.hypot(*v)
            normal = (-v[1] / size, v[0] / size)
            if normal[0] * other[0] + normal[1] * other[1] > 0:  # on the side away from the other arrow
                normal = (-normal[0], -normal[1])
            spots = [(along, out) for out in (1.0, 1.35) for along in (0.56, 0.44, 0.68, 0.8)]
            along, out = next((sp for sp in spots if clear(sp[0] * v[0] * scale + 25 * sp[1] * normal[0],
                                                           sp[0] * v[1] * scale + 17 * sp[1] * normal[1], text)), spots[0])
            f.label((along * v[0], along * v[1]), text, colour, offset=(25 * out * normal[0], -17 * out * normal[1]))
        ta, tb = math.atan2(a[1], a[0]), math.atan2(b[1], b[0])
        gap = (tb - ta + math.pi) % (2 * math.pi) - math.pi
        spots = [(r, ta + gap * part) for r in (0.56, 0.7) for part in (0.5, 0.36, 0.64)]  # on the bisector, or a little off it
        r, at = next((sp for sp in spots if clear(sp[0] * math.cos(sp[1]) * scale, sp[0] * math.sin(sp[1]) * scale, read[2])), spots[0])
        f.label((r * math.cos(at), r * math.sin(at)), read[2], "purple")
    return f


def unit_and_square(p, lang="en"):
    """Checkpoint 1's example: the columns of an exact rotation end on the circle, at a right angle."""
    return _circle(EX_Q, ("q_1", "q_2"))


def your_drift(p, lang="en"):
    """Checkpoint 1's brief: the columns of the variant's M and the circle of radius 1 (givens)."""
    M = p["frame"]["M"]
    return _circle(((M[0][0], M[1][0]), (M[0][1], M[1][1])), ("m_1", "m_2"))


def drift_read(p, lang="en"):
    """After checkpoint 1: the same two columns with what M^T M says about them: lengths and angle."""
    M = p["frame"]["M"]
    k = show(p, lang)["k1"]
    return _circle(((M[0][0], M[1][0]), (M[0][1], M[1][1])), ("m_1", "m_2"),
                   read=(k["len_short"][0], k["len_short"][1], k["angle"] + "^\\circ"))


def _rotation_cells(columns, unknown=(), label="R ="):
    """A rotation as cells, one colour per column; `unknown` cells are outlined."""
    values = [[columns[j][i] for j in range(3)] for i in range(3)]
    return matrix(values, cell=(58, 46), cols={0: "blue", 1: "orange", 2: "teal"}, strong=list(unknown),
                  fills={cell: "purple" for cell in unknown}, label=label)


def holes(p, lang="en"):
    """Checkpoint 1's brief: the rotation with its five known entries and a question mark in the
    four cells to find."""
    f = p["frame"]
    den, h = f["den"], f["hole"]
    r1 = [Fraction(v, den) for v in f["r1"]]
    r2 = [Fraction(v, den) if k != h else "?" for k, v in enumerate(f["r2"])]
    return _rotation_cells([r1, r2, ["?", "?", "?"]], unknown=[(h, 1), (0, 2), (1, 2), (2, 2)])


def your_frame(p, lang="en"):
    """After checkpoint 1: the three columns of the rotation in space, each at a right angle to the
    other two, and (dashed, red) the other candidate for the third one."""
    den = p["frame"]["den"]
    _, _, r1, r2, r3 = _frame(p)
    a, b, c = (tuple(v / den for v in r) for r in (r1, r2, r3))
    mirror = tuple(-v for v in c)
    ends = ((1.25, 0, 0), (0, 1.25, 0), (0, 0, 1.25))
    stubs = [tuple(-0.48 * t for t in e) for e in ends]
    turn, tilt = Space.best_view([a, b, c], axis_lines=True)
    f = Space((-1.25, 1.25), (-1.25, 1.25), (-1.25, 1.25), turn=turn, tilt=tilt, scale=105, pad=26,
              fit=[a, b, c, mirror, tuple(s + t for s, t in zip(a, b)), *ends, *stubs])
    for end, stub in zip(ends, stubs):
        f.arrow(stub, end, "gray", width=1.2)
    f.polygon([(0, 0, 0), a, tuple(s + t for s, t in zip(a, b)), b], "gray", opacity=0.1, stroke=False)
    f.right_angle((0, 0, 0), a, b)
    f.arrow((0, 0, 0), mirror, "red", width=1.6, dashed=True)
    lines = [((0, 0, 0), v) for v in (a, b, c, mirror)]
    lines += [((0, 0, 0), e) for e in ends] + [((0, 0, 0), e) for e in stubs]
    for end, name in zip(ends, "xyz"):
        f.label(end, name, "gray", **f.place(end, name, lines, dist=10))
    for v, colour, name in ((a, "blue", "r_1"), (b, "orange", "r_2"), (c, "teal", "r_3")):
        f.vector(v, colour, width=2.8)
    for v, colour, name in ((a, "blue", "r_1"), (b, "orange", "r_2"), (c, "teal", "r_3"), (mirror, "red", "-r_3")):
        f.label(v, name, colour, **f.place(v, name, lines))
    f.point((0, 0, 0), color="ink", r=3)
    return f


# ---- space: cameras and frames

def _page_cam(v):
    """Camera coordinates (x right, y down, z forward) as a point of the drawing: x towards the
    reader, z to the right of the page, y down the page."""
    return (float(v[0]), float(v[2]), -float(v[1]))


def _page_world(v):
    return tuple(float(t) for t in v)


def _along(start, direction, length):
    return tuple(s + length * t for s, t in zip(start, direction))


def _unit(v):
    n = math.sqrt(sum(float(t) ** 2 for t in v)) or 1.0
    return tuple(float(t) / n for t in v)


def _pyramid_points(tip, right, down, forward, size):
    def at(sx, sy, depth=1.0):
        return tuple(tip[k] + size * (depth * forward[k] + sx * right[k] + sy * down[k]) for k in range(3))
    base = [at(-0.6, -0.42), at(0.6, -0.42), at(0.6, 0.42), at(-0.6, 0.42)]
    mark = [at(-0.2, -0.42), at(0.2, -0.42), at(0, -0.66)]
    return base, mark


def _pyramid(f, tip, right, down, forward, size, colour="gray"):
    """A camera at `tip` (points of the drawing): the pyramid of what it sees, and a small triangle
    over the top edge of its image. Returns its edges, for `place(avoid=...)`."""
    base, mark = _pyramid_points(tip, right, down, forward, size)
    f.polygon(base, colour, opacity=0.12, width=1.2)
    for q in base:
        f.segment(tip, q, colour, width=1.1)
    f.polygon(mark, colour, opacity=0.4, width=1.0)
    return [(tip, q) for q in base] + list(zip(base, base[1:] + base[:1]))


def _seg_gap(a, b, c, d) -> float:
    """The distance between the segments ab and cd of the page: 0 when they cross."""
    def cross(o, p, q):
        return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])

    if (cross(a, b, c) > 0) != (cross(a, b, d) > 0) and (cross(c, d, a) > 0) != (cross(c, d, b) > 0):
        return 0.0

    def to_seg(p, s, e):
        dx, dy = e[0] - s[0], e[1] - s[1]
        k = max(0.0, min(1.0, ((p[0] - s[0]) * dx + (p[1] - s[1]) * dy) / ((dx * dx + dy * dy) or 1.0)))
        return math.hypot(p[0] - s[0] - k * dx, p[1] - s[1] - k * dy)

    return min(to_seg(a, c, d), to_seg(b, c, d), to_seg(c, a, b), to_seg(d, a, b))


def _view(groups, turns, tilts, apart=(), long=()):
    """The (turn, tilt) from which the arrows of every group stand apart on the page and none is seen
    end-on. A group holds the directions of arrows that start at one point. (Space.best_view takes all
    its vectors as starting at one point, which asks for more than a scene with two frames needs.)

    `apart` holds pairs of lists of segments of space (two frames, each with what starts from it),
    each with a weight. With it, a view is first judged by its flaws, weighed: an arrow seen at under
    45 per cent of its length (2, the worst: it hides in the camera's pyramid), two arrows of a group
    under 12 degrees apart on the page (1), a segment of one list that crosses a segment of the other
    or comes within 3 per cent of the drawing's size (the pair's weight), an arrow of `long` seen at under
    70 per cent of its length (2: the camera's z axis, which its pyramid hides). Then by its blemishes, the
    same with 55 per cent, 15 degrees and 5 per cent. Among the views with the fewest of both the best
    worst case wins, as without `apart`. (The worst case alone is often a flaw no view mends, such as
    a camera's axis close to the line between the two frames, and leaves the rest to chance.)"""
    best = None
    for turn in turns:
        for tilt in tilts:
            a, e = math.radians(turn), math.radians(tilt)
            ca, sa, se, ce = math.cos(a), math.sin(a), math.sin(e), math.cos(e)
            score, flaws, blemishes = math.pi, 0, 0
            for group in groups:
                shown = []
                for x, y, z in group:
                    u, v = ca * x - sa * y, ce * z + se * (sa * x + ca * y)
                    size = math.sqrt(x * x + y * y + z * z) or 1.0
                    score = min(score, 2.2 * math.hypot(u, v) / size)  # an arrow seen at under half its length costs
                    flaws += 2 * (math.hypot(u, v) / size < 0.45)
                    blemishes += 2 * (math.hypot(u, v) / size < 0.55)
                    shown.append(math.atan2(v, u))
                for i in range(len(shown)):
                    for j in range(i + 1, len(shown)):
                        gap = abs(shown[i] - shown[j]) % (2 * math.pi)
                        score = min(score, gap, 2 * math.pi - gap)
                        flaws += min(gap, 2 * math.pi - gap) < math.radians(12)
                        blemishes += min(gap, 2 * math.pi - gap) < math.radians(15)
            if apart:
                page = lambda q: (ca * q[0] - sa * q[1], ce * q[2] + se * (sa * q[0] + ca * q[1]))
                flat = [([(page(s), page(t)) for s, t in one], [(page(s), page(t)) for s, t in other], weight)
                        for one, other, weight in apart]
                us = [q[0] for one, other, _ in flat for seg in one + other for q in seg]
                vs = [q[1] for one, other, _ in flat for seg in one + other for q in seg]
                size = max(max(us) - min(us), max(vs) - min(vs)) or 1.0
                gaps = [(_seg_gap(*s, *t) / size, weight) for one, other, weight in flat for s in one for t in other]
                flaws += sum(weight for g, weight in gaps if g < 0.03)
                for x, y, z in long:
                    flaws += 2 * (math.hypot(ca * x - sa * y, ce * z + se * (sa * x + ca * y)) < 0.7 * math.sqrt(x * x + y * y + z * z))
                blemishes += sum(weight for g, weight in gaps if g < 0.05)
            key = (-flaws, -blemishes, score) if apart else (score,)
            if best is None or key > best[0]:
                best = (key, turn, tilt)
    return best[1], best[2]


def _space(points, groups, room=430.0, cap=60.0, turns=None, tilts=(14, 20, 26, 32, 38), apart=(), long=()):
    """A drawing of space cut to `points`, seen so that the arrows of each group stand apart, at most
    `room` pixels wide or tall."""
    turn, tilt = _view(groups, turns or range(-145, -99, 5), tilts, apart, long)  # near the textbook view, from the same side
    box = [(min(q[i] for q in points), max(q[i] for q in points)) for i in range(3)]
    probe = Space(*box, turn=turn, tilt=tilt, scale=1, pad=0, fit=points)
    scale = min(cap, room / max(probe.width, probe.height, 1e-9))
    return Space(*box, turn=turn, tilt=tilt, scale=scale, pad=30, fit=points)


def _two_frames(ref, cols, at, link, ray, ray_name, room=430.0):
    """A scene with two frames, drawn in the coordinates of the frame `ref` ("cam" or "world"), whose
    axes are gray. The other frame has its origin at the point `at` and its axes along `cols`
    (three unit vectors in the coordinates of `ref`), in colour. The camera is a pyramid; the world
    has a square of its ground. `link` names the dashed arrow from the origin to `at`; `ray` is a
    direction in the coordinates of `ref`, drawn in green from the camera and named `ray_name`."""
    to_page = _page_cam if ref == "cam" else _page_world
    O = (0.0, 0.0, 0.0)
    P = to_page(at)
    reach = math.sqrt(sum(float(t) ** 2 for t in at))
    L = max(1.8, min(3.4, 0.34 * reach))
    ref_axes = [to_page(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    other_axes = [to_page(c) for c in cols]
    cam_at, cam_axes = (O, ref_axes) if ref == "cam" else (P, other_axes)
    world_at, world_axes = (P, other_axes) if ref == "cam" else (O, ref_axes)
    ray_dir = _unit(to_page(ray))
    ray_tip = _along(cam_at, ray_dir, 1.9 * L)
    base, mark = _pyramid_points(cam_at, *cam_axes, 0.38 * L)
    ground = [world_at, _along(world_at, world_axes[0], L), _along(_along(world_at, world_axes[0], L), world_axes[1], L),
              _along(world_at, world_axes[1], L)]
    ends_ref = [_along(O, a, 1.25 * L) for a in ref_axes]
    ends_other = [_along(P, a, 1.25 * L) for a in other_axes]
    points = [O, P, ray_tip] + base + mark + ground + ends_ref + ends_other
    points += [_along(q, a, 0.28 * L) for q, a in zip(ends_ref + ends_other, ref_axes + other_axes)]  # room for the names
    back = tuple(-t for t in P)  # the dashed arrow, as it leaves the far frame
    here, there = ref_axes + [P], other_axes + [back]
    (here if ref == "cam" else there).append(ray_dir)
    cam_segs = [(cam_at, ray_tip)] + [(cam_at, q) for q in base] + list(zip(base, base[1:] + base[:1]))
    near = [(O, e) for e in ends_ref] + (cam_segs if ref == "cam" else [])
    far = [(P, e) for e in ends_other] + (cam_segs if ref == "world" else [])
    apart = [(near, far, 1)]
    f = _space(points, [here, there], room=room, turns=range(-175, -54, 5), tilts=(14, 20, 26, 32, 38, 44, 50),
               apart=apart, long=[cam_axes[2]])

    f.polygon(ground, "gray", opacity=0.13, stroke=False)
    lines = _pyramid(f, cam_at, *cam_axes, 0.38 * L)
    lines += [(O, e) for e in ends_ref] + [(P, e) for e in ends_other] + [(O, P), (cam_at, ray_tip)]
    lines += list(zip(ground, ground[1:] + ground[:1]))
    sub_ref, sub_other = ("c", "w") if ref == "cam" else ("w", "c")
    f.arrow(O, P, "ink", width=1.3, dashed=True)
    for end in ends_ref:
        f.arrow(O, end, "gray", width=1.5)
    for end, colour in zip(ends_other, AXIS_COLOURS):
        f.arrow(P, end, colour, width=2.6)
    f.arrow(cam_at, ray_tip, "green", width=2.4)
    f.point(O, color="ink", r=3.2)
    f.point(P, color="ink", r=3.2)
    for end, name in zip(ends_ref, "xyz"):
        text = f"{name}_{sub_ref}"
        f.label(end, text, "gray", **f.place(end, text, lines, dist=11))
    for end, name, colour in zip(ends_other, "xyz", AXIS_COLOURS):
        text = f"{name}_{sub_other}"
        f.label(end, text, colour, **f.place(end, text, lines, dist=11))
    f.label(ray_tip, ray_name, "green", **f.place(ray_tip, ray_name, lines, dist=11))
    middle = tuple(0.5 * t for t in P)
    f.label(middle, link, "ink", **f.place(middle, link, lines, dist=11))
    return f


def _columns(N, den):
    return [tuple(Fraction(N[i][j], den) for i in range(3)) for j in range(3)]


def your_pose(p, lang="en"):
    """Checkpoint 2's brief: the scene in the frame the pose is given in. Mode w2c: in camera
    coordinates, with the world's origin at t and the world's axes along the columns of R. Mode c2w:
    in world coordinates, with the camera at C and its axes along the columns of Q. The direction d is
    given in the same frame."""
    N, den, v, d, origin, ray = _pose(p)
    if p["pose"]["mode"] == "w2c":
        return _two_frames("cam", _columns(N, den), v, "t", d, "d")
    return _two_frames("world", _columns(N, den), v, "C", d, "d")


def other_side(p, lang="en"):
    """After checkpoint 2: the same scene in the other frame, where the answers are: the origin
    found, the axes along the rows of the matrix, and the direction turned."""
    N, den, v, d, origin, ray = _pose(p)
    if p["pose"]["mode"] == "w2c":
        return _two_frames("world", _columns(_T(N), den), origin, "C", ray, "R^\\top d")
    return _two_frames("cam", _columns(_T(N), den), origin, "t", ray, "Q^\\top d")


def floor_plan(p, lang="en"):
    """Checkpoint 2's example: a camera in a floor plan. The world's origin is reached from the camera
    by going -4 along the camera's first axis and 3 along its second: that is t. The point -t is
    somewhere else."""
    a, b = PLAN_R
    C = PLAN_C
    t = (-(a[0] * C[0] + a[1] * C[1]), -(b[0] * C[0] + b[1] * C[1]))  # (-4, 3)
    f = Plane((-1.6, 7.6), (-3.6, 2.6), scale=46, pad=18)
    f.grid()
    f.axes(names=("x_w", "y_w"))
    f.numbers(1)
    corner = (C[0] + t[0] * a[0], C[1] + t[0] * a[1])
    f.segment(C, corner, "blue", width=1.5, dashed=True)
    f.segment(corner, (0, 0), "orange", width=1.5, dashed=True)
    f.right_angle(corner, C, (0, 0), size=8)
    tip_a, tip_b = (C[0] + a[0], C[1] + a[1]), (C[0] + b[0], C[1] + b[1])
    f.arrow(C, tip_a, "blue", width=2.8)
    f.arrow(C, tip_b, "orange", width=2.8)
    lines = [(C, corner), (corner, (0, 0)), (C, tip_a), (C, tip_b), ((-1.6, 0), (7.6, 0)), ((0, -3.6), (0, 2.6))]
    f.point(C, color="ink", r=4.2)
    f.point((0, 0), color="ink", r=3.4)
    wrong = (-t[0], -t[1])
    f.point(wrong, color="red", hollow=True, r=4)
    f.label(wrong, "-t", "red", **f.place(wrong, "-t", lines))
    f.label(C, "C", "ink", **f.place(C, "C", lines + [wrong]))
    f.label(tip_a, "x_c", "blue", **f.place(tip_a, "x_c", lines))
    f.label(tip_b, "y_c", "orange", **f.place(tip_b, "y_c", lines))
    mid1 = ((C[0] + corner[0]) / 2, (C[1] + corner[1]) / 2)
    mid2 = (corner[0] / 2, corner[1] / 2)
    f.label(mid1, _dec(t[0], 0), "blue", **f.place(mid1, "-4", lines, dist=11))
    f.label(mid2, "+" + _dec(t[1], 0), "orange", **f.place(mid2, "+3", lines, dist=11))
    return f


def _rig(p, lang, ref):
    """The two cameras of checkpoint 3 and the point P, in body coordinates (`ref` 0) or in the
    coordinates of camera 1 (`ref` 1)."""
    w = WORDS[lang]
    R1, t1, R2, t2, X1, R12, X2 = _pair(p)
    C1 = [-x for x in _apply(_T(R1), t1)]
    C2 = [-x for x in _apply(_T(R2), t2)]
    W = _apply(_T(R1), _sub(X1, t1))
    if ref == 0:
        to_page, place = _page_world, lambda X: X
        axes1, axes2 = R1, R2                      # the rows of a pose's rotation are the camera's axes in the body
        names = ("x", "y", "z")
    else:
        to_page, place = _page_cam, lambda X: _add(_apply(R1, X), t1)
        axes1, axes2 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]], _mul(R2, _T(R1))  # the rows of R12: camera 2's axes, as camera 1 sees them
        names = ("x_1", "y_1", "z_1")
    A, B, Q, O = (to_page(place(X)) for X in (C1, C2, W, [0, 0, 0]))
    here = A if ref else O  # the origin of the frame the picture is drawn in
    spread = max(math.dist(A, B), math.dist(A, Q), math.dist(B, Q))
    L = max(1.6, min(3.0, 0.22 * spread))
    axes1 = [to_page(r) for r in axes1]
    axes2 = [to_page(r) for r in axes2]
    ref_axes = [to_page(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    ends = [_along(here, a, 1.5 * L) for a in ref_axes]
    shapes = [_pyramid_points(A, *axes1, 0.7 * L), _pyramid_points(B, *axes2, 0.7 * L)]
    points = [A, B, Q, here] + ends + [_along(e, a, 0.3 * L) for e, a in zip(ends, ref_axes)]
    points += [_along(A, axes1[2], -0.8 * L), _along(B, axes2[2], -0.8 * L)]  # room behind each camera, for its name
    for base, mark in shapes:
        points += base + mark
    floor = min(q[2] for q in points) - 0.4 * L if ref == 0 else None
    drops = [(q, (q[0], q[1], floor)) for q in (A, B, Q)] if ref == 0 else []
    if drops:
        on = [b for _, b in drops] + [(O[0], O[1], floor)]
        points += [(x, y, floor) for x in (min(q[0] for q in on) - 0.5 * L, max(q[0] for q in on) + 0.5 * L)
                   for y in (min(q[1] for q in on) - 0.5 * L, max(q[1] for q in on) + 0.5 * L)]
    way = lambda a, b: tuple(t - s for s, t in zip(a, b))
    down = [(0.0, 0.0, -1.0)] if ref == 0 else []
    groups = [[way(A, Q), axes1[2]] + ([way(A, B)] if ref else []) + down, [way(B, Q), axes2[2]] + ([way(B, A)] if ref else []) + down,
              [way(Q, A), way(Q, B)] + down, list(ref_axes)]
    if ref:
        groups[0] += ref_axes[:2]  # camera 1 stands at the origin of its own picture
        groups.pop()
    f = _space(points, groups, room=440)
    lines = []
    if drops:
        on = [b for _, b in drops] + [(O[0], O[1], floor)]
        xs, ys = [q[0] for q in on], [q[1] for q in on]
        x0, x1, y0, y1 = min(xs) - 0.5 * L, max(xs) + 0.5 * L, min(ys) - 0.5 * L, max(ys) + 0.5 * L
        f.polygon([(x0, y0, floor), (x1, y0, floor), (x1, y1, floor), (x0, y1, floor)], "gray", opacity=0.09, stroke=False)
    for a, b in drops:
        f.segment(a, b, "gray", width=1.1, dashed=True)
        f.point(b, color="gray", r=2.2)
        lines.append((a, b))
    for end in ends:
        f.arrow(here, end, "gray", width=1.5)
    lines += [(here, e) for e in ends]
    if ref:
        f.segment(A, B, "purple", width=1.8)
        lines.append((A, B))
    lines += _pyramid(f, A, *axes1, 0.7 * L, "blue")
    lines += _pyramid(f, B, *axes2, 0.7 * L, "orange")
    f.segment(A, Q, "blue", width=1.1, dashed=True)
    f.segment(B, Q, "orange", width=1.1, dashed=True)
    lines += [(A, Q), (B, Q)]
    f.point(A, color="blue", r=3.4)
    f.point(B, color="orange", r=3.4)
    f.point(Q, color="green", r=4.2)
    if not ref:
        f.point(O, color="ink", r=3)
    for end, name in zip(ends, names):
        f.label(end, name, "gray", **f.place(end, name, lines, dist=11))
    f.label(Q, "P", "green", **f.place(Q, "P", lines))
    solids = [base + [tip] for (base, _), tip in zip(shapes, (A, B))]
    inside = [s[:4] for s in solids] + [[s[4], s[k], s[(k + 1) % 4]] for s in solids for k in range(4)]
    for at, forward, text, colour in ((A, axes1[2], w["camera1"], "blue"), (B, axes2[2], w["camera2"], "orange")):
        # behind the camera, away from its pyramid: the name is looked for around points behind the
        # tip, then around the tip further out, and takes the first spot that is clear
        (x0, y0), (x1, y1) = f.px(at), f.px(_along(at, forward, -1.0))
        step = math.hypot(x1 - x0, y1 - y0)
        tries = [(_along(at, forward, -k / step), 8) for k in (18.0, 34.0, 50.0, 70.0) if step > 12]
        tries += [(at, 16), (at, 40), (at, 64)]
        for near, dist in tries + [tries[0]]:  # when no spot is clear, the first one
            spot = f.place(near, text, lines + [Q], dist=dist, inside=inside)
            if _clear(f, f._taken[-1], lines + [(Q, Q)], inside):
                break
            f._taken.pop()  # not clear: forget the spot, and try the next one
        else:
            spot = f.place(near, text, lines + [Q], dist=dist, inside=inside)
        f.note(near, text, colour, offset=spot["offset"], anchor=spot["anchor"])
    return f


def _clear(f, box, segments, shapes) -> bool:
    """Whether the label box (pixels) of `place` keeps 3 pixels off every segment and out of every
    shape. (`place` returns its best spot even when no spot is clear; this tells the two apart.)"""
    x0, y0, x1, y1 = box[0] - 3, box[1] - 3, box[2] + 3, box[3] + 3
    if box[0] < 0 or box[1] < 0 or box[2] > f.width or box[3] > f.height:
        return False
    for a, b in segments:
        (ax, ay), (bx, by) = f.px(a), f.px(b)
        n = max(1, int(math.hypot(bx - ax, by - ay) / 3))
        if any(x0 <= ax + (bx - ax) * k / n <= x1 and y0 <= ay + (by - ay) * k / n <= y1 for k in range(n + 1)):
            return False
    for shape in shapes:
        pts = [f.px(q) for q in shape]
        for gx, gy in ((x, y) for x in (x0, (x0 + x1) / 2, x1) for y in (y0, (y0 + y1) / 2, y1)):
            inside = False
            for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
                if (ay > gy) != (by > gy) and gx < ax + (gy - ay) * (bx - ax) / (by - ay):
                    inside = not inside
            if inside:
                return False
    return True


def two_cameras(p, lang="en"):
    """Checkpoint 3's brief: the two cameras on the body and the point P, in body coordinates (givens)."""
    return _rig(p, lang, 0)


def seen_from_one(p, lang="en"):
    """After checkpoint 3: the same scene in the coordinates of camera 1."""
    return _rig(p, lang, 1)


# ---- checkpoint 4: patches

def _grey(values, size: float = 46):
    """A patch of two rows of two pixels as grey squares with their numbers. The greys run from a middle
    grey (0) to white (FULL), not from black: a number stays readable on its pixel."""
    fills = {}
    for i, r in enumerate(values):
        for j, v in enumerate(r):
            level = round(105 + 150 * min(1.0, max(0.0, float(v) / FULL)))
            fills[(i, j)] = f"rgb({level},{level},{level})"
    return matrix(values, cell=size, fills=fills, shade=1.0, brackets=False)


def _signed(values, size: float = 46):
    """A pattern, or a multiple of one: its numbers on light cells where they are positive and on darker
    cells where they are negative."""
    fills = {(i, j): ("rgb(246,246,246)" if v > 0 else "rgb(176,176,176)" if v < 0 else "rgb(212,212,212)")
             for i, r in enumerate(values) for j, v in enumerate(r)}
    # a fraction on one line, 3/2: stacked, its minus sign sits too close to the bar on a dark cell
    shown = [[v if isinstance(v, float) or Fraction(v).denominator == 1 else f"{Fraction(v).numerator}/{Fraction(v).denominator}"
              for v in r] for r in values]
    return matrix(shown, cell=size, fills=fills, shade=1.0, brackets=False)


def _square(flat):
    return [list(flat[:2]), list(flat[2:])]


def four_patterns(p, lang="en"):
    """Checkpoint 4's brief: the four patterns of the basis."""
    w = WORDS[lang]
    return row(*[_signed(_square(h)) for h in PATTERNS],
               captions=[f"$h_{k + 1}$: {name}" for k, name in enumerate(w["patterns"])], gap=44)


def _recipe(x, c):
    """c1 h1 + c2 h2 + c3 h3 + c4 h4 = the patch, each term as a patch of numbers."""
    terms = [_signed(_square(_nums([c[k] * v for v in PATTERNS[k]]))) for k in range(4)]  # halves as decimals: 10.5
    captions = [f"${_combo([c[k]], [f'h_{k + 1}'])}$" for k in range(4)]
    return row(*terms, _grey(_square(x)), captions=captions + ["$x$"], between=["+", "+", "+", "="], gap=34)


def example_recipe(p, lang="en"):
    """Checkpoint 4's worked example: the patch 9, 3 / 4, 2 as a sum of the four patterns."""
    x = [v for r in EX_PATCH for v in r]
    return _recipe(x, [int(_dot(h, x)) for h in PATTERNS])


def your_patch(p, lang="en"):
    """Checkpoint 4's brief: the variant's patch (given)."""
    return _grey(p["patch"]["x"], size=52)


def your_recipe(p, lang="en"):
    """After checkpoint 4: the variant's patch as a sum of the four patterns."""
    x, c, order, built, rest = _patch(p)
    return _recipe(x, c)


def kept_and_left_out(p, lang="en"):
    """After checkpoint 4: the patch built from the two largest coordinates, plus what is left out,
    is the patch."""
    w = WORDS[lang]
    x, c, order, built, rest = _patch(p)
    return row(_grey(_square(_nums(built)), size=52), _signed(_square(_nums(rest)), size=52), _grey(_square(x), size=52),
               captions=[w["built"], w["left_out"], w["patch"]], between=["+", "="], gap=40)


# ---- words and numbers the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    """What the labels, the briefs and the after pages say in numbers: `k1` to `k4`, one per checkpoint."""
    w = WORDS[lang]

    # ---- checkpoint 1
    f = p["frame"]
    den, h = f["den"], f["hole"]
    M, G, r1, r2, r3 = _frame(p)
    m1, m2 = [M[0][0], M[1][0]], [M[0][1], M[1][1]]
    tenths = lambda v: [_dec(Fraction(t, 10), 1) for t in v]
    g = [[Fraction(v, 100) for v in r] for r in G]
    lengths = [math.sqrt(G[0][0] / 100), math.sqrt(G[1][1] / 100)]
    angle = math.degrees(math.acos(G[0][1] / math.sqrt(G[0][0] * G[1][1])))
    rows = _mul(M, _T(M))
    raw = _cross(r1, r2)
    shown2 = [_tex(Fraction(v, den)) if k != h else "?" for k, v in enumerate(r2)]
    terms = [rf"{_br(r1[k])} \cdot " + ("n" if k == h else _br(r2[k])) for k in range(3)]
    k1 = {
        "G": [[float(v) for v in r] for r in g],
        "work": [f"{_products(tenths(a), tenths(b))} = {_dec(_dot(a, b) / 100)}" for a, b in ((m1, m1), (m1, m2), (m2, m2))],
        "len": [(rf"\sqrt{{{_dec(g[k][k])}}} \approx {lengths[k]:.3f}" if G[k][k] != 100 else "1") for k in (0, 1)],
        "len_short": [f"{lengths[k]:.2f}" if G[k][k] != 100 else "1" for k in (0, 1)],
        "unit": [G[0][0] == 100, G[1][1] == 100],
        "long": [G[0][0] > 100, G[1][1] > 100],
        "angle": f"{angle:.1f}", "narrow": G[0][1] > 0,
        "rows": [[v / 100 for v in r] for r in rows],
        "r1": _texs([Fraction(v, den) for v in r1]), "r2": shown2,
        "r2_full": _texs([Fraction(v, den) for v in r2]),
        "place": w["place"][h], "hole_row": h + 1,
        "hole_eq": " + ".join(terms) + " = 0",
        "hole_n": r2[h], "hole": _tex(Fraction(r2[h], den)),
        "size_eq": _squares(r2) + f" = {den * den}",
        "other_sign": _tex(Fraction(-r2[h], den)),
        "other_dot": _tex(Fraction(_dot(r1, r2) - 2 * r1[h] * r2[h], den * den)),
        "n1": r1, "n2": r2, "raw": raw, "n3": r3,
        "cross_work": [rf"{_br(r1[a])} \cdot {_br(r2[b])} - {_br(r1[b])} \cdot {_br(r2[a])} = {raw[k]}"
                       for k, (a, b) in enumerate(((1, 2), (2, 0), (0, 1)))],
        "r3": _texs([Fraction(v, den) for v in r3]),
        "mirror": _texs([Fraction(-v, den) for v in r3]),
        "N": [[c[i] for c in (r1, r2, r3)] for i in range(3)],
        "R": [[_tex(Fraction(c[i], den)) for c in (r1, r2, r3)] for i in range(3)],
        "third_size": _squares(r3) + f" = {den * den}",
        "den2": den * den,
    }

    # ---- checkpoint 2
    N, pden, v, d, origin, ray = _pose(p)
    Nt = _T(N)
    Ntv, Ntd = _apply(Nt, v), _apply(Nt, d)
    straight = [Fraction(-x, pden) for x in _apply(N, v)]
    k2 = {
        "Nt": Nt, "Ntv": Ntv, "Ntd": Ntd, "origin": origin, "ray": ray,
        "v_work": [f"{_products(Nt[k], v)} = {Ntv[k]}" for k in range(3)],
        "d_work": [f"{_products(Nt[k], d)} = {Ntd[k]}" for k in range(3)],
        "minus_v": [-x for x in v],
        "straight": _texs(straight), "straight_whole": all(x.denominator == 1 for x in straight),
        "v_len": f"{_squares(v)} = {_dot(v, v)}", "origin_len": f"{_squares(origin)} = {_dot(origin, origin)}",
        "d_len": f"{_squares(d)} = {_dot(d, d)}", "ray_len": f"{_squares(ray)} = {_dot(ray, ray)}",
        "rows": [_texs([Fraction(x, pden) for x in r]) for r in N],
        "forward": _texs([Fraction(x, pden) for x in N[2]]),
        "back": [-x // pden for x in _apply(N, origin)],
    }

    # ---- checkpoint 3
    pair = p["pair"]
    R1, t1, R2, t2, X1, R12, X2 = _pair(p)
    qden = pair["den"]
    whole = lambda A: [[int(x * qden) for x in r] for r in A]
    N12 = whole(R12)
    W = _ints(_apply(_T(R1), _sub(X1, t1)))
    t12 = _ints(_sub(t2, _apply(R12, t1)))
    shifted = _sub(X1, t1)
    one, two = ((_bm, pair["S"]), (_over, pair["N"])) if pair["aligned"] == 1 else ((_over, pair["N"]), (_bm, pair["S"]))
    rot = lambda kind, A, frac: kind(A) if kind is _bm else kind(A, qden, frac)
    k3 = {
        "R1": rot(*one, "frac"), "R2": rot(*two, "frac"), "R1_small": rot(*one, "tfrac"), "R2_small": rot(*two, "tfrac"),
        "R1t": rot(one[0], _T(one[1]), "frac"), "other": 2 if pair["aligned"] == 1 else 1,
        "N12": N12, "Nt": _T(pair["N"]), "St": _T(pair["S"]),
        "shifted": shifted, "W": W, "turned": _ints(_apply(R12, shifted)), "X2": _ints(X2),
        "N12_work": [f"{_products(N12[k], shifted)} = {_dot(N12[k], shifted)}" for k in range(3)],
        "t12": t12, "R12X1": _ints(_apply(R12, X1)),
        "not_transposed": whole(_mul(R2, R1)), "swapped": whole(_mul(_T(R1), R2)),
        "column": _squares([N12[k][0] for k in range(3)]) + f" = {qden * qden}",
        "columns_dot": f"{_products([N12[k][0] for k in range(3)], [N12[k][1] for k in range(3)])} = 0",
        "from_origin": [f"{_squares(shifted)} = {_dot(shifted, shifted)}",
                        f"{_squares(_sub(_ints(X2), t2))} = {_dot(W, W)}"],
        "plain": _ints(_add(_apply(R12, X1), _sub(t2, t1))),
    }

    # ---- checkpoint 4
    x, c, order, built, rest = _patch(p)
    keep = order[1]
    dropped = sorted(order[2:])
    e2 = sum(c[k] ** 2 for k in dropped)
    total = _dot(x, x)
    names = [f"h_{k + 1}" for k in range(4)]
    k4 = {
        "x": x, "c": c,
        "work": [rf"\tfrac12\,({_signed_sum(SIGNS[k], x)}) = {c[k]}" for k in range(4)],
        "keep": keep + 1, "kept_name": w["patterns"][keep], "kept": [c[0], c[keep]],
        "dropped": [k + 1 for k in dropped], "dropped_c": [c[k] for k in dropped],
        "dropped_names": [w["patterns"][k] for k in dropped],
        "built": _square(_nums(built)), "rest": _square(_nums(rest)),
        "built_combo": _combo([c[0], c[keep]], [names[0], names[keep]]),
        "rest_combo": _combo([c[k] for k in dropped], [names[k] for k in dropped]),
        "first_pixel": rf"{_br(c[0])} \cdot \tfrac12 + {_br(c[keep])} \cdot {_br(_tex(PATTERNS[keep][0]))} = {_dec(built[0], 1)}",
        "e2": e2, "e2_work": _squares([c[k] for k in dropped]) + f" = {e2}",
        "rest_work": _squares([_dec(v, 1) for v in rest]) + f" = {e2}",
        "error": _root(e2), "error_shown": _root_simplified(e2), "error_dec": f"{math.sqrt(e2):.3f}", "error_whole": math.isqrt(e2) ** 2 == e2,
        "added": sum(abs(c[k]) for k in dropped),
        "energy_x": _squares(x) + f" = {total}", "energy_c": _squares(c) + f" = {total}",
        "kept_energy": c[0] ** 2 + c[keep] ** 2, "share": round(100 * (c[0] ** 2 + c[keep] ** 2) / total),
        "means": w["means"][keep - 1], "lost": w["lost"][keep - 1],
        "raw": [2 * v for v in c],
    }
    return {"k1": k1, "k2": k2, "k3": k3, "k4": k4}
