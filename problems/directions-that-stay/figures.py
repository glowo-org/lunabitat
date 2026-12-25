"""Figures of directions-that-stay (D-020), and the numbers its pages show (`show`).

One colour for one role on every page: blue is the first arrow of a pair (u, the eigenvector v1,
where e1 lands), orange the second (w, v2, where e2 lands), teal the third (where e3 lands);
purple is a shape that a map carries (the letter F, a cell of a grid) and a curve worked out from
the matrix; green is a result (an eigenvalue on the axis of numbers, the axis of a turn); gray
marks guides and what was there before the map (dashed, or faint under the new arrow).

Briefs draw the givens only: the two arrows of checkpoint 1 without their images (a drawing of
A u beside u would give the factor away), the letter of checkpoint 3 on squared paper, with no
line along an eigenvector, and where the unit arrows of checkpoint 4 land, without the axis.
"""
import math
from fractions import Fraction

from draw import Plane, Space, fit, row, tick_step

# the fixed example of the overview and of the briefs of checkpoints 1 and 2: no variant has it
# (variants.py: every entry of a variant's matrix is whole, and this pair of directions is kept out)
E = [[2, 1], [0.5, 1.5]]             # E (2, 1) = 5/2 (2, 1) and E (-1, 1) = (-1, 1)
E_STAYS = [(2, 1), (-1, 1)]
E_TURNED = [(1, 2), (-1, 2.5), (0.5, -2)]  # none on a direction that stays, neither they nor their images on an axis
E_TRIALS = (2, 2.5)                  # det(E - 2 I) = -1/2, det(E - 5/2 I) = 0

F_SHAPE = [[0.2, 0.1], [0.2, 0.9], [0.8, 0.9], [0.8, 0.7], [0.4, 0.7], [0.4, 0.58], [0.7, 0.58], [0.7, 0.4],
           [0.4, 0.4], [0.4, 0.1]]   # a letter F inside the unit square: it shows a flip
FAINT = {"blue": "#a9c1f5", "orange": "#f6b896"}  # an arrow before the map, under the arrow after it

WORDS = {
    "en": {"turned": "turned", "stays": "still on their own lines", "blue": "× 5/2", "orange": "× 1",
           "area_left": "$\\lambda = 2$: the letter still has an area", "flat": "$\\lambda = 5/2$: pressed flat onto a line",
           "curve": "det($A - \\lambda I$)"},
    "vi": {"turned": "bị quay đi", "stays": "vẫn trên đường thẳng của mình", "blue": "× 5/2", "orange": "× 1",
           "area_left": "$\\lambda = 2$: chữ cái vẫn còn diện tích", "flat": "$\\lambda = 5/2$: bị ép thành một đoạn thẳng",
           "curve": "det($A - \\lambda I$)"},
}


# ---- helpers

def _apply(M, v):
    return [sum(m * t for m, t in zip(r, v)) for r in M]


def _primitive(v):
    """A whole vector without a common factor, its first nonzero entry positive."""
    g = math.gcd(*(int(x) for x in v))
    w = [int(x) // g for x in v]
    lead = next(x for x in w if x)
    return [-x for x in w] if lead < 0 else w


def _eigen(A):
    """l1 < l2, the eigenvalues of the variant's matrix, and an eigenvector of each with whole entries."""
    (a, b), (c, d) = A
    trace, det = a + d, a * d - b * c
    root = math.isqrt(trace * trace - 4 * det)
    l1, l2 = (trace - root) // 2, (trace + root) // 2
    return l1, l2, _primitive([b, l1 - a]), _primitive([b, l2 - a])


def _kept(p):
    """The arrow of checkpoint 1 that keeps its direction and the one that is turned: (name, vector,
    image, colour) of each."""
    A = p["A"]
    arrows = {"u": (p["u"], "blue"), "w": (p["w"], "orange")}
    other = "w" if p["keeps"] == "u" else "u"
    return tuple((name, arrows[name][0], _apply(A, arrows[name][0]), arrows[name][1]) for name in (p["keeps"], other))


def _tex(v):
    """A fraction as the pages show it: a whole number as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _br(v) -> str:
    """A number as a factor in a product: negative ones in brackets."""
    return f"({_tex(v)})" if Fraction(v) < 0 else str(_tex(v))


def _terms(pairs) -> str:
    """`3x - y` from ((3, "x"), (-1, "y")): a sum written out; a coefficient 1 is left out, a zero term too.
    A term without a name is a number."""
    out = ""
    for c, name in pairs:
        c = Fraction(c)
        if c == 0:
            continue
        size = "" if abs(c) == 1 and name else str(_tex(abs(c)))
        out += ((" - " if c < 0 else " + ") + size + name) if out else (("-" if c < 0 else "") + size + name)
    return out or "0"


def _frame(points, room, high=46.0, low=7.0, clear=26, least=0):
    """A plane around the points with its grid, and the step of its numbers; `least` units to every
    side of the origin at least, so that two flat arrows do not get a strip."""
    around = [(-least, -least), (least, least)] if least else [(0, 0)]
    x, y, s = fit(around + [tuple(q) for q in points], room=room, high=high, low=low, clear=clear)
    f = Plane(x, y, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step)
    return f, step


def _axes_lines(f):
    """The two axes of a plane as segments, for `place(avoid=...)`: a name on an axis reads as crossed out."""
    return [((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1))]


def _cell(u, v, a=1, b=1):
    """The corners of the cell on a u and b v."""
    return [(0, 0), (a * u[0], a * u[1]), (a * u[0] + b * v[0], a * u[1] + b * v[1]), (b * v[0], b * v[1])]


def _heading(v) -> float:
    return math.degrees(math.atan2(v[1], v[0]))


def _turn_mark(f, a, b, radius, colour="gray"):
    """A curved arrow about the origin from the direction of a to that of b, the short way."""
    start = _heading(a)
    sweep = (_heading(b) - start + 180) % 360 - 180
    f.turn_arrow((0, 0), radius, start, start + sweep, colour, width=1.4)
    return Plane.arc_segments((0, 0), radius, start, start + sweep)


# ---- the overview: arrows that are turned, and arrows that stay on their line

def stay_or_turn(p, lang="en"):
    """The example map E on five arrows: three that it turns, and the two that stay on their lines."""
    w = WORDS[lang]
    panels = []
    for stays in (False, True):
        f = Plane(x=(-2, 6), y=(-3, 4), scale=33, pad=14)
        f.grid()
        f.axes()
        if stays:
            for v, colour in zip(E_STAYS, ("blue", "orange")):
                image = _apply(E, v)
                f.line((0, 0), v, "gray", width=1.2, dashed=True)
                f.arrow((0, 0), v, FAINT[colour], width=5)
                f.arrow((0, 0), image, colour, width=2.4)
                f.note(image, w[colour], colour, offset=(16, 12) if colour == "blue" else (-34, 4))
        else:
            for v in E_TURNED:
                image = _apply(E, v)
                f.arrow((0, 0), v, "gray", width=1.6, dashed=True)
                f.arrow((0, 0), image, "purple", width=2.4)
                _turn_mark(f, v, image, 0.55 * min(math.hypot(*v), math.hypot(*image)))
        f.point((0, 0), color="gray", r=3)
        panels.append(f)
    return row(*panels, captions=[w["turned"], w["stays"]], gap=36)


# ---- checkpoint 1: turned or only stretched

def your_arrows(p, lang="en"):
    """The two arrows u and w of the variant (givens). Where they land is not drawn: the fields ask for it,
    and A u beside u would show which of the two stays and by what factor."""
    u, w = p["u"], p["w"]
    f, step = _frame([u, w], room=300, least=2)
    f.axes()
    f.numbers(step)
    arrows = [((0, 0), u), ((0, 0), w)] + _axes_lines(f)
    f.vector(u, "blue", width=2.6).vector(w, "orange", width=2.6)
    f.label(u, "u", "blue", **f.place(u, "u", arrows))
    f.label(w, "w", "orange", **f.place(w, "w", arrows))
    return f


def one_stays(p, lang="en"):
    """After checkpoint 1: both arrows before (faint) and after. The one that stays lies on its dashed
    line; the other has a curved arrow from where it was to where it is."""
    (kn, kv, ki, kc), (tn, tv, ti, tc) = _kept(p)
    f, step = _frame([kv, ki, tv, ti], room=400)
    f.axes()
    f.numbers(step)
    f.line((0, 0), kv, "gray", width=1.3, dashed=True)
    f.arrow((0, 0), kv, FAINT[kc], width=5)
    f.arrow((0, 0), tv, FAINT[tc], width=5)
    f.arrow((0, 0), ki, kc, width=2.4)
    f.arrow((0, 0), ti, tc, width=2.4)
    # at least 34 pixels from the origin and 20 pixels long, so that a small turn still shows a curve and not
    # only its head
    sweep = math.radians(abs((_heading(ti) - _heading(tv) + 180) % 360 - 180))
    arc = _turn_mark(f, tv, ti, max(0.5 * min(math.hypot(*tv), math.hypot(*ti)), 34 / f.s, 20 / sweep / f.s))
    lines = [((0, 0), kv), ((0, 0), ki), ((0, 0), tv), ((0, 0), ti)] + arc + _axes_lines(f)
    line = f.visible((0, 0), kv)
    lines += [line] if line else []
    for at, name, colour in ((ki, f"A{kn}", kc), (ti, f"A{tn}", tc), (kv, kn, kc), (tv, tn, tc)):
        f.label(at, name, colour, **f.place(at, name, lines + [kv, ki, tv, ti], dist=13 if name.startswith("A") else 17))
    return f


# ---- checkpoint 2: the factors

def pressed_flat(p, lang="en"):
    """The example map E with a trial number subtracted from its diagonal: with 2 the letter still
    has an area, with 5/2, an eigenvalue of E, it is pressed flat onto a line."""
    w = WORDS[lang]
    letter = [(2 * x, 2 * y) for x, y in F_SHAPE]
    panels = []
    for lam in E_TRIALS:
        M = [[E[0][0] - lam, E[0][1]], [E[1][0], E[1][1] - lam]]
        image = [tuple(_apply(M, q)) for q in letter]
        f = Plane(x=(-1, 3), y=(-2, 2), scale=56, pad=14)
        f.grid()
        f.axes()
        f.polygon(letter, "gray", opacity=0.12, dashed=True, width=1.4)
        if abs(M[0][0] * M[1][1] - M[0][1] * M[1][0]) < 1e-9:
            ends = (min(image), max(image))
            f.line(*ends, "gray", width=1.1, dashed=True)
            f.segment(*ends, "purple", width=4)
        else:
            f.polygon(image, "purple", opacity=0.18)
        panels.append(f)
    return row(*panels, captions=[w["area_left"], w["flat"]], gap=36)


def where_it_is_zero(p, lang="en"):
    """After checkpoint 2: the determinant of A - lambda I as lambda runs along an axis of numbers. It is a
    parabola, and it crosses zero at the two eigenvalues. Heights are scaled to fit; only the axis of
    lambda has numbers."""
    w = WORDS[lang]
    l1, l2, _, _ = _eigen(p["A"])
    lo, hi = min(l1, 0) - 1.4, max(l2, 0) + 1.4

    def height(t):
        return (t - l1) * (t - l2)

    scale = min(46.0, 420 / (hi - lo))
    steps = 80
    ts = [lo + (hi - lo) * k / steps for k in range(steps + 1)]
    top, bottom = max(height(t) for t in ts), min(height(t) for t in ts)
    unit = (top - bottom) * scale / 210  # one unit of the drawing is this much of the determinant
    f = Plane(x=(lo, hi), y=(bottom / unit - 0.7, top / unit + 0.3), scale=scale, pad=22)
    f.arrow((lo, 0), (hi, 0), "gray", width=1.2)
    f.label((hi, 0), "\\lambda", "gray", offset=(-4, -13))
    curve = [(t, height(t) / unit) for t in ts]
    for a, b in zip(curve, curve[1:]):
        f.segment(a, b, "purple", width=2.2)
    for k in range(math.ceil(lo), math.floor(hi) + 1):
        f.segment((k, -3 / scale), (k, 3 / scale), "gray", width=1)
        if k not in (l1, l2):  # between the two roots the curve runs under the axis, so the numbers go above it
            f.note((k, 0), str(k).replace("-", "−"), offset=(0, -13 if l1 < k < l2 else 13))
    for lam, side in ((l1, -1), (l2, 1)):  # the roots: their numbers in green, below the axis and outwards
        f.point((lam, 0), color="green", r=4.4)
        f.label((lam, 0), str(lam), "green", offset=(9 * side, 16))
    left = abs(curve[0][1]) >= abs(curve[-1][1])  # the name of the curve at its higher end, inside the frame
    end = curve[0] if left else curve[-1]
    f.note(end, w["curve"], "purple", offset=(10 if left else -10, 8), anchor="start" if left else "end")
    return f


# ---- checkpoint 3: the directions

def _letter():
    return [(2 * x, 2 * y) for x, y in F_SHAPE]


def your_warp(p, lang="en"):
    """The variant's map on squared paper (given): a letter before (dashed) and after. No line of the
    picture runs along an eigenvector."""
    A = p["A"]
    before = _letter()
    after = [tuple(_apply(A, q)) for q in before]
    f, step = _frame(before + after, room=380, high=40, clear=12)
    f.axes()
    f.numbers(step)
    f.polygon(after, "purple", opacity=0.18)
    f.polygon(before, "gray", opacity=0.14, dashed=True, width=1.4)
    return f


def on_its_own_grid(p, lang="en"):
    """After checkpoint 3: the paper ruled along the two eigenvectors. One cell before (dashed) and after:
    each side is only stretched along its own direction."""
    A = p["A"]
    l1, l2, v1, v2 = _eigen(A)
    Av1, Av2 = _apply(A, v1), _apply(A, v2)
    before, after = _cell(v1, v2), _cell(v1, v2, l1, l2)
    f, step = _frame([v1, v2, Av1, Av2] + before + after, room=430, clear=30)
    f.sheet(v1, v2, opacity=0.32)
    f.axes()
    f.numbers(step)
    f.polygon(after, "purple", opacity=0.16)
    f.polygon(before, "gray", opacity=0.14, dashed=True, width=1.4)
    f.arrow((0, 0), v1, FAINT["blue"], width=5)
    f.arrow((0, 0), v2, FAINT["orange"], width=5)
    f.vector(Av1, "blue", width=2.4).vector(Av2, "orange", width=2.4)
    lines = [((0, 0), v1), ((0, 0), v2), ((0, 0), Av1), ((0, 0), Av2)]
    lines += list(zip(after, after[1:] + after[:1])) + list(zip(before, before[1:] + before[:1])) + _axes_lines(f)
    for at, name, colour in ((Av1, "Av_1", "blue"), (Av2, "Av_2", "orange"), (v1, "v_1", "blue"), (v2, "v_2", "orange")):
        # the tip of v lies on the arrow A v when the factor is positive: its name stands further off
        f.label(at, name, colour, **f.place(at, name, lines + [v1, v2, Av1, Av2], dist=17 if name.startswith("v") else 13))
    return f


# ---- checkpoint 4: the axis of a turn

UNITS = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
TRIAD = ("blue", "orange", "teal")


def _turn(p):
    """The columns of R, the unit vector along its axis in the sense of the turn, and the angle in
    radians, from the antisymmetric part of R: (R32 - R23, R13 - R31, R21 - R12) = 2 sin(angle) axis."""
    den = p["den"]
    R = [[v / den for v in r] for r in p["N"]]
    cols = [tuple(R[i][j] for i in range(3)) for j in range(3)]
    k = (R[2][1] - R[1][2], R[0][2] - R[2][0], R[1][0] - R[0][1])
    size = math.sqrt(sum(t * t for t in k))
    angle = math.atan2(size / 2, (R[0][0] + R[1][1] + R[2][2] - 1) / 2)
    return cols, tuple(t / size for t in k), angle


def _about(axis, angle, v):
    """v turned about the unit vector `axis` by `angle` (Rodrigues' formula)."""
    c, s = math.cos(angle), math.sin(angle)
    dot = sum(a * b for a, b in zip(axis, v))
    cross = (axis[1] * v[2] - axis[2] * v[1], axis[2] * v[0] - axis[0] * v[2], axis[0] * v[1] - axis[1] * v[0])
    return tuple(c * v[i] + s * cross[i] + (1 - c) * dot * axis[i] for i in range(3))


def _whole_axis(p):
    """The axis as the page after checkpoint 4 prints it: whole entries without a common factor, the first
    one that is not zero positive. It is the cross product of two rows of R - I."""
    N, den = p["N"], p["den"]
    M = [[N[i][j] - (den if i == j else 0) for j in range(3)] for i in range(3)]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        n = [M[i][1] * M[j][2] - M[i][2] * M[j][1], M[i][2] * M[j][0] - M[i][0] * M[j][2], M[i][0] * M[j][1] - M[i][1] * M[j][0]]
        if any(n):
            return _primitive(n)
    raise ValueError("R is the identity")


def _side(view):
    """How well a side shows the turn (`Space.best_view`): the smallest angle between two drawn lines, up to
    20 degrees, then how open the circles are; None where an arrow comes too much towards the reader."""
    if min(view.seen) < 0.5 or min(view.opens) < 0.3:
        return None
    return min(min(view.gaps), 0.35) + 0.15 * min(min(view.opens), 0.8)


def _turn_space(p, with_axis: bool):
    """The unit arrows before (gray) and after (blue, orange, teal) the turn, seen from one side on both
    pages; with the axis (green: the arrow v as the page prints it, and the rest of its line dashed) and
    the arcs along which the three tips travel on the page after."""
    cols, axis, angle = _turn(p)
    reach = 1.3
    v = _whole_axis(p)
    size = math.sqrt(sum(t * t for t in v))
    ends = [tuple(reach * t / size for t in v), tuple(-reach * t / size for t in v)]
    # one side for both pages: the arrows and both halves of the axis apart first of all, then the circles
    # about the axis seen open, not from their edge
    turn, tilt = Space.best_view([list(UNITS) + cols + ends], turns=range(-175, -4, 5), tilts=(12, 18, 24, 30, 36, 42),
                                 axes=False, faces=[axis], score=_side)
    steps = max(6, int(math.degrees(angle) / 6))
    paths = [[_about(axis, angle * k / steps, e) for k in range(steps + 1)] for e in UNITS] if with_axis else []
    drawn = list(UNITS) + cols + ([*ends] if with_axis else []) + [(0, 0, 0)] + [q for path in paths for q in path]
    f = Space((-1.3, 1.3), (-1.3, 1.3), (-1.3, 1.3), turn=turn, tilt=tilt, scale=118, pad=30, fit=drawn)
    lines = [((0, 0, 0), e) for e in UNITS] + [((0, 0, 0), c) for c in cols]
    if with_axis:
        f.segment(ends[1], (0, 0, 0), "green", width=1.8, dashed=True)
        f.arrow((0, 0, 0), ends[0], "green", width=2.4)
        lines.append((ends[1], ends[0]))
        for path in paths:
            for a, b in zip(path, path[1:]):
                f.segment(a, b, "gray", width=1.1)
            lines += list(zip(path, path[1:]))
    for e in UNITS:
        f.arrow((0, 0, 0), e, "gray", width=1.6, dashed=True)
    for c, colour in zip(cols, TRIAD):
        f.arrow((0, 0, 0), c, colour, width=2.6)
    f.point((0, 0, 0), color="ink", r=3)
    for k, (e, c, colour) in enumerate(zip(UNITS, cols, TRIAD), start=1):
        f.label(c, f"Re_{k}", colour, **f.place(c, f"Re_{k}", lines, dist=11))
        f.label(e, f"e_{k}", "gray", **f.place(e, f"e_{k}", lines, dist=11))
    if with_axis:
        f.label(ends[0], "v", "green", **f.place(ends[0], "v", lines, dist=11))
    return f


def your_turn(p, lang="en"):
    """The variant's rotation (given): where the three unit arrows land. The axis is not drawn."""
    return _turn_space(p, with_axis=False)


def the_axis(p, lang="en"):
    """After checkpoint 4: the same picture with the axis, and the arcs of the three tips about it."""
    return _turn_space(p, with_axis=True)


# ---- the numbers the pages show (judge.py page_values)

def show(p, lang="en"):
    """Everything the pages write besides the givens, under `sh`: the products and the factor of checkpoint
    1; trace, determinant, polynomial and eigenvalues of checkpoint 2; the two singular matrices and their
    null vectors of checkpoint 3; R - I, the axis, the trace and the cosine of checkpoint 4. As whole numbers
    or LaTeX, ready for the templates."""
    A = p["A"]
    (a, b), (c, d) = A
    (kn, kv, ki, _), (tn, tv, ti, _) = _kept(p)
    lam = Fraction(ki[0], kv[0])
    l1, l2, v1, v2 = _eigen(A)
    trace, det = a + d, a * d - b * c
    M1 = [[a - l1, b], [c, d - l1]]
    M2 = [[a - l2, b], [c, d - l2]]
    which = 1 if lam == l1 else 2

    N, den = p["N"], p["den"]
    M = [[N[i][j] - (den if i == j else 0) for j in range(3)] for i in range(3)]
    axis = _whole_axis(p)
    diagonal = [N[k][k] for k in range(3)]
    tr = Fraction(sum(diagonal), den)
    cos = (tr - 1) / 2
    sh = {
        # checkpoint 1
        "kept": kn, "kept_vec": kv, "kept_image": ki, "turned": tn, "turned_image": ti,
        "lam": int(lam), "lam_negative": lam < 0, "size": abs(int(lam)),
        "ratios": [_tex(Fraction(ti[0], tv[0])), _tex(Fraction(ti[1], tv[1]))],
        # checkpoint 2
        "trace": trace, "det": det, "p": -trace, "q": det, "l1": l1, "l2": l2,
        "trace_sum": _terms(((a, ""), (d, ""))),
        "expand": rf"({a} - \lambda)({d} - \lambda) - {_br(b)} \cdot {_br(c)}",
        "poly": _terms(((1, r"\lambda^2"), (-trace, r"\lambda"), (det, ""))),
        "factored": rf"(\lambda {'-' if l1 > 0 else '+'} {abs(l1)})(\lambda {'-' if l2 > 0 else '+'} {abs(l2)})",
        "ad": a * d, "bc": b * c, "sum": _terms(((l1, ""), (l2, ""))), "product": rf"{_br(l1)} \cdot {_br(l2)}",
        "other": l2 if which == 1 else l1,
        # checkpoint 3
        "M1": M1, "M2": M2, "eq1": _terms(((M1[0][0], "x"), (M1[0][1], "y"))), "eq2": _terms(((M2[0][0], "x"), (M2[0][1], "y"))),
        "v1": v1, "v2": v2, "Av1": _apply(A, v1), "Av2": _apply(A, v2),
        "row": M1[0], "row_image": _apply(A, M1[0]),
        "which": which, "l1_negative": l1 < 0,
        # checkpoint 4
        "M": M, "axis": axis, "Nv": _apply(N, axis),
        "diagonal_sum": _terms(tuple((t, "") for t in diagonal)), "tr": _tex(tr),
        "cos": _tex(cos),
        "degrees": round(math.degrees(math.acos(cos))), "top_left": _tex(Fraction(N[0][0], den)),
    }
    return {"sh": sh}
