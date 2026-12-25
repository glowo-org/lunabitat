"""Figures of again-and-again (D-020), and the numbers its pages show (`show`).

One colour for one role on every page: blue is the piece of a vector along the first eigenvector,
the one of the larger eigenvalue (and so the place where a coasting tracker comes to rest); orange is
the piece along the second eigenvector, which fades (and so the steps of the object, which are that
piece's velocity); green is a result (the frame that S^n jumps to, the last vector of the power
iteration); purple is derived (the vectors between the start and the result); gray marks guides.
Pixels are drawn in ink, with their brightness as their fill.

Briefs draw the givens only: the first frames of a motion, the pixels, the first pass of the filter.
What a field asks for (the state at frame n, the resting place, the pixels after k passes, M^3 x0)
is drawn on after pages. The frame of `first_frames` depends on the start and its first step only, so
it does not show where the object comes to rest.
"""
import math
from fractions import Fraction

from draw import Plane, canvas, fit, grey, tick_step

WORDS = {
    "en": {"frame": "frame {}", "rest": "at rest", "middle": "middle", "position": "position", "offset": "offset",
           "velocity": "velocity", "start": "start", "pass": "pass {}", "pixel": "pixel {}", "mean": "mean",
           "ring": "neighbours too"},
    "vi": {"frame": "khung hình {}", "rest": "đứng yên", "middle": "giữa", "position": "vị trí", "offset": "độ lệch",
           "velocity": "vận tốc", "start": "ban đầu", "pass": "lượt {}", "pixel": "điểm ảnh {}", "mean": "trung bình",
           "ring": "cũng kề nhau"},
}
ROW_LINE = "#eef0f3"
START_OFFSET = 100  # the object of checkpoint 2's pictures starts this many pixels from the middle, at rest

# the map of the overview: eigenvalues 5/4 along (2, 1) and 5/8 along (-1, 1); no variant has them
OVERVIEW = {"v1": (2, 1), "v2": (-1, 1), "l1": 1.25, "l2": 0.625, "c": (1, 3)}


# ------------------------------------------------------------------ arithmetic, in fractions

def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def _inv2(M):
    (a, b), (c, d) = M
    det = Fraction(a * d - b * c)
    return [[d / det, -b / det], [-c / det, a / det]]


def _track(p):
    """The coasting tracker: d, F, V (first entries 1, the eigenvalue 1 first), its inverse, the
    coordinates of the start, and the states of frames 0 to n."""
    t = p["track"]
    d = Fraction(*t["d"])
    F = [[Fraction(1), Fraction(1)], [Fraction(0), d]]
    V = [[Fraction(1), Fraction(1)], [Fraction(0), d - 1]]
    Vinv = _inv2(V)
    c = _apply(Vinv, t["x0"])
    states = [[Fraction(v) for v in t["x0"]]]
    for _ in range(t["n"]):
        states.append(_apply(F, states[-1]))
    return d, F, V, Vinv, c, states


def _steer(p):
    """The steering camera: S, its eigenvalues l1 > l2, V (first entries 1) and its inverse."""
    s = p["steer"]
    k, d = Fraction(*s["k"]), Fraction(*s["d"])
    trace, det = 1 + d, d + k
    disc = trace * trace - 4 * det
    root = Fraction(math.isqrt(disc.numerator), math.isqrt(disc.denominator))
    l1, l2 = (trace + root) / 2, (trace - root) / 2
    S = [[Fraction(1), Fraction(1)], [-k, d]]
    V = [[Fraction(1), Fraction(1)], [l1 - 1, l2 - 1]]
    return k, d, S, l1, l2, V, _inv2(V)


def _steer_states(p, count):
    """The states of an object that starts START_OFFSET pixels from the middle, at rest."""
    S = _steer(p)[2]
    states = [[Fraction(START_OFFSET), Fraction(0)]]
    for _ in range(count):
        states.append(_apply(S, states[-1]))
    return states


def _blur(p):
    """The blur of the ring: a, its second eigenvalue, the mean, the details and the pixels pass by pass."""
    b = p["blur"]
    a = Fraction(*b["a"])
    lam = 1 - 3 * a
    mean = Fraction(sum(b["x"]), 3)
    detail = [v - mean for v in b["x"]]
    passes = [[mean + lam ** j * v for v in detail] for j in range(b["k"] + 1)]
    return a, lam, mean, detail, passes


def _power(p):
    """The filter on two pixels: the vectors x0 to x4, and the eigenvalues as floats."""
    M, x = p["power"]["M"], p["power"]["x0"]
    xs = [x]
    for _ in range(4):
        xs.append(_apply(M, xs[-1]))
    trace, det = M[0][0] + M[1][1], M[0][0] * M[1][1] - M[0][1] ** 2
    root = math.sqrt(trace * trace - 4 * det)
    return M, xs, trace, det, (trace + root) / 2, (trace - root) / 2


# ------------------------------------------------------------------ numbers as the pages write them

def _tex(v):
    """A fraction as a page shows it: a whole number as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _texs(v):
    return [_texs(r) for r in v] if isinstance(v, (list, tuple)) else _tex(v)


def _br(v) -> str:
    """A number as a factor in a product: a negative one in brackets."""
    return f"({_tex(v)})" if Fraction(v) < 0 else str(_tex(v))


def _pow(base, n) -> str:
    """A power of a fraction in LaTeX."""
    base = Fraction(base)
    inner = str(_tex(base))
    return (rf"\left({inner}\right)^{{{n}}}" if base.denominator > 1 or base < 0 else rf"{inner}^{{{n}}}")


def _typed(v) -> str:
    """A fraction as the learner types it."""
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def _typed_pow(base, n) -> str:
    return f"({_typed(base)})^{n}"


def _sum_tex(terms) -> str:
    """LaTeX of c1 t1 + c2 t2 + ...: a coefficient 1 is left out, a zero term too."""
    out = ""
    for c, name in terms:
        c = Fraction(c)
        if c == 0:
            continue
        size = "" if abs(c) == 1 else str(_tex(abs(c))) + r"\,"
        out += ((" - " if c < 0 else " + ") + size + name) if out else (("-" if c < 0 else "") + size + name)
    return out or "0"


def _typed_sum(constant, coef, power) -> str:
    """A constant plus a coefficient times a power, as the learner types it: `17 - 2*(1/2)^6`."""
    coef = Fraction(coef)
    size = "" if abs(coef) == 1 else (_typed(abs(coef)) if abs(coef).denominator == 1 else f"({_typed(abs(coef))})") + "*"
    if not constant:
        return ("-" if coef < 0 else "") + size + power
    return f"{_typed(constant)} {'-' if coef < 0 else '+'} {size}{power}"


def _dec(v, digits=4) -> str:
    """A decimal for a page, rounded to `digits` places."""
    return f"{float(v):.{digits}f}"


def _root_tex(trace, det, sign) -> str:
    """(trace ± sqrt(trace^2 - 4 det)) / 2 in its shortest form."""
    disc = trace * trace - 4 * det
    s = 1
    for k in range(math.isqrt(disc), 1, -1):
        if disc % (k * k) == 0:
            s = k
            break
    m = disc // (s * s)
    if m == 1:
        return str(_tex(Fraction(trace + sign * s, 2)))
    op = "+" if sign > 0 else "-"
    if trace % 2 == 0 and s % 2 == 0:
        return rf"{trace // 2} {op} {'' if s == 2 else s // 2}\sqrt{{{m}}}"
    return rf"\tfrac{{{trace} {op} {'' if s == 1 else s}\sqrt{{{m}}}}}{{2}}"


def show(p, lang="en"):
    """What the pages show besides the givens: the matrices in LaTeX, and, for the after pages, the
    eigenvalues, the coordinates and the answers with the steps that lead to them."""
    # ---- part 1: the coasting tracker
    t = p["track"]
    d, F, V, Vinv, c, states = _track(p)
    n = t["n"]
    xn = states[-1]
    by_dot = _apply([list(r) for r in zip(*V)], t["x0"])
    tr = {
        "F": _texs(F), "d": _tex(d), "n": n, "p0": t["x0"][0], "speed": abs(t["x0"][1]),
        "left": t["x0"][1] < 0,
        "Vinv": _texs(Vinv), "v2": _texs([1, d - 1]), "c": _texs(c),
        "c2_br": _br(c[1]), "dn": _pow(d, n), "dn_value": _tex(d ** n), "xn": _texs(xn),
        "xn_typed": [_typed_sum(c[0], c[1], _typed_pow(d, n)), _typed_sum(0, c[1] * (d - 1), _typed_pow(d, n))],
        "rest": _tex(c[0]), "by_dot": _texs(by_dot),
    }

    # ---- part 2: the steering camera
    k, sd, S, l1, l2, V2, V2inv = _steer(p)
    m = p["steer"]["n"]
    slow = _mul([[V2[0][0], 0], [V2[1][0], 0]], V2inv)   # the part of S^n that carries l1^n
    fast = _mul([[0, V2[0][1]], [0, V2[1][1]]], V2inv)   # and the part that carries l2^n
    Sn = [[l1 ** m * slow[i][j] + l2 ** m * fast[i][j] for j in range(2)] for i in range(2)]
    after = _steer_states(p, m)
    st = {
        "S": _texs(S), "k": _tex(k), "d": _tex(sd), "n": m, "l1": _tex(l1), "l2": _tex(l2),
        "trace": _tex(1 + sd), "det": _tex(sd + k),
        "V": _texs(V2), "Vinv": _texs(V2inv), "L": _texs([[l1, 0], [0, l2]]),
        "powers": [[_pow(l1, m), 0], [0, _pow(l2, m)]],
        "formula": [[_sum_tex([(slow[i][j], _pow(l1, m)), (fast[i][j], _pow(l2, m))]) for j in range(2)] for i in range(2)],
        "decimal": [[_dec(v) for v in row] for row in Sn],
        "start": START_OFFSET, "offset_n": _dec(after[m][0], 1),
    }

    # ---- part 3: the blur on a ring
    a, lam, mean, detail, passes = _blur(p)
    kk = p["blur"]["k"]
    f = lam ** kk
    bl = {
        "a": _tex(a), "centre": _tex(1 - 2 * a), "keeps_nothing": a == Fraction(1, 2), "kernel": [_tex(a), _tex(1 - 2 * a), _tex(a)],
        "B": _texs([[1 - 2 * a if i == j else a for j in range(3)] for i in range(3)]),
        "k": kk, "x": p["blur"]["x"], "lam": _tex(lam), "negative": lam < 0, "size": _tex(abs(lam)),
        "mean": _tex(mean), "detail": _texs(detail), "f": _tex(f), "lam_k": _pow(lam, kk),
        "xk": _texs(passes[-1]), "darker": _texs([f * v for v in p["blur"]["x"]]),
    }

    # ---- part 4: the filter on two pixels
    M, xs, trace, det, e1, e2 = _power(p)
    g = math.gcd(*xs[3])
    short = [v // g for v in xs[3]]
    image = _apply(M, short)
    top, bottom = sum(a_ * b_ for a_, b_ in zip(short, image)), sum(v * v for v in short)
    rq = Fraction(top, bottom)
    pw = {
        "M": M, "x": xs[:4], "factor": g, "short": short, "image": image, "top": top, "bottom": bottom,
        "rq": _dec(rq), "rq_exact": (rq * 10000).denominator == 1, "rq_value": f"{float(rq):g}", "trace": trace,
        "det_term": f"{'+' if det > 0 else '-'} {abs(det)}",
        "l1": _root_tex(trace, det, 1), "l1_decimal": _dec(e1),
        "whole": math.isqrt(trace * trace - 4 * det) ** 2 == trace * trace - 4 * det,
        "ratio": _dec(e2 / e1, 2), "negative": e2 < 0, "gap": _dec(e1 - float(rq), 3),
        "undivided": top * g * g,
        "row1": _sum_tex([(M[0][0], "u"), (M[0][1], "v")]), "row2": _sum_tex([(M[1][0], "u"), (M[1][1], "v")]),
    }
    return {"tr": tr, "st": st, "bl": bl, "pw": pw}


# ------------------------------------------------------------------ drawing helpers

def _fmt(v) -> str:
    v = float(v)
    return (str(int(round(v))) if abs(v - round(v)) < 1e-9 else f"{v:g}").replace("-", "−")


def _ticks(lo, hi, scale):
    """Whole numbers along an axis from lo to hi, drawn with `scale` pixels to the unit."""
    step = tick_step(scale)
    return range(math.ceil(lo / step - 1e-9) * step, math.floor(hi + 1e-9) + 1, step)


def _strip(rows, lo, hi, w, *, mark=None, mark_color="gray", step_color="orange", highlight=None, first_label=None,
           axis_name=None, width=380):
    """Positions along a row of the image, frame under frame: `rows` is a list of (name, position,
    position of the frame before or None). `mark` (value, text) is a dashed line down all the rows,
    `highlight` the index of the row drawn as a result, `first_label` a text over the first step."""
    left, top, row_h = 84, (30 if mark else 12), 30
    base = top + len(rows) * row_h
    f = canvas(left + width + 30, base + (46 if axis_name else 30))

    def X(v):
        return left + (float(v) - lo) / (hi - lo) * width

    f.segment((left, base), (left + width, base), "gray", width=1.2)
    for tick in _ticks(lo, hi, width / (hi - lo)):
        f.segment((X(tick), base), (X(tick), base + 4), "gray", width=1.2)
        f.note((X(tick), base + 14), _fmt(tick))
    if axis_name:
        f.note((left + width / 2, base + 32), axis_name)
    if mark:
        f.segment((X(mark[0]), top - 8), (X(mark[0]), base), mark_color, width=1.4, dashed=True)
        f.note((X(mark[0]), top - 18), mark[1], mark_color)
    for i, (name, pos, before) in enumerate(rows):
        y = top + (i + 0.5) * row_h
        result = highlight == i
        f.segment((left, y), (left + width, y), ROW_LINE, width=1)
        f.note((left - 14, y), name, "green" if result else "gray", anchor="end")
        if before is not None:
            a, b = X(before), X(pos)
            if abs(b - a) > 9:
                f.arrow((a, y), (b - math.copysign(5, b - a), y), step_color, width=1.8)
            elif abs(b - a) > 1:
                f.segment((a, y), (b, y), step_color, width=1.8)
            f.point((a, y), color="gray", hollow=True, r=3)
            if i == 1 and first_label:
                f.label(((a + b) / 2, y - 12), first_label, step_color, upright=True)
        f.point((X(pos), y), color="green" if result else "ink", r=4.4)
    return f


def _rows(positions, w):
    return [(w["frame"].format(i), positions[i], positions[i - 1] if i else None) for i in range(len(positions))]


def _signed(v) -> str:
    return ("+" if v > 0 else "−") + _fmt(abs(v))


# ------------------------------------------------------------------ the overview

def again_and_again(p, lang="en"):
    """The overview: one point through the same map three times, split along the two eigenvectors."""
    o = OVERVIEW
    v1, v2, (c1, c2) = o["v1"], o["v2"], o["c"]
    f = Plane(x=(-2, 5), y=(-1, 5), scale=46)
    f.grid()
    f.line((0, 0), v1, "blue", width=1.2)
    f.line((0, 0), v2, "orange", width=1.2)
    f.vector(v1, "blue", "v_1", label_at=0.55, side="right")
    f.vector(v2, "orange", "v_2", label_at=0.55, side="left")
    names = ["x", "Ax", "A^2x", "A^3x"]
    for t, name in enumerate(names):
        a, b = c1 * o["l1"] ** t, c2 * o["l2"] ** t
        foot = (a * v1[0], a * v1[1])
        point = (foot[0] + b * v2[0], foot[1] + b * v2[1])
        f.segment(foot, point, "orange", width=2.2, dashed=True)
        f.point(foot, color="blue", r=3.4)
        f.point(point, color="ink", r=4.2)
        f.label(point, name, "ink", offset=(12, -10) if t else (-12, -10), anchor="start" if t else "end")
    return f


# ------------------------------------------------------------------ checkpoint 1: a tracker that coasts

def first_frames(p, lang="en"):
    """Checkpoint 1: the object at frame 0 and where the tracker puts it at frame 1. The frame of the
    picture depends on the position and the first step only."""
    w = WORDS[lang]
    p0, w0 = p["track"]["x0"]
    reach = 1.5 * abs(w0) + 1
    lo, hi = max(0, math.floor(min(p0, p0 + w0) - reach)), math.ceil(max(p0, p0 + w0) + reach)  # 0 is the edge of the image
    return _strip(_rows([p0, p0 + w0], w), lo, hi, w, first_label=_signed(w0), axis_name=w["position"], width=340)


def split_state(p, lang="en"):
    """Checkpoint 1, after: the states in the plane of position and velocity. x0 is c1 v1 (blue,
    along the axis of positions) plus c2 v2 (orange); the states of the frames slide along the
    orange piece towards its start."""
    w = WORDS[lang]
    d, F, V, Vinv, c, states = _track(p)
    x0 = [float(v) for v in states[0]]
    base = (float(c[0]), 0.0)
    xs, ys = [0.0, x0[0], base[0]], [0.0, x0[1]]
    lo_x, hi_x = min(xs) - 1, max(xs) + 2
    lo_y, hi_y = min(ys), max(ys)
    pad = 0.35 * (hi_y - lo_y)
    lo_y, hi_y = lo_y - pad, hi_y + pad
    left, top, width, height = 58, 22, 400, 190
    f = canvas(left + width + 74, top + height + 22)

    def at(q):
        return (left + (float(q[0]) - lo_x) / (hi_x - lo_x) * width, top + (hi_y - float(q[1])) / (hi_y - lo_y) * height)

    # the axis of positions (velocity 0) and the axis of velocities (position 0)
    f.segment(at((lo_x, 0)), at((hi_x, 0)), "gray", width=1.2)
    f.segment(at((0, lo_y)), at((0, hi_y)), "gray", width=1.2)
    under = x0[1] > 0  # numbers and names go on the side of the axis that the states are not on
    for tick in _ticks(0, hi_x - 1, width / (hi_x - lo_x)):
        if tick:
            f.segment(at((tick, 0)), (at((tick, 0))[0], at((tick, 0))[1] + (4 if under else -4)), "gray", width=1.2)
            f.note(at((tick, 0)), _fmt(tick), offset=(0, 14 if under else -14))
    for tick in _ticks(min(ys), max(ys), height / (hi_y - lo_y)):
        if tick:
            f.segment(at((0, tick)), (at((0, tick))[0] - 4, at((0, tick))[1]), "gray", width=1.2)
            f.note(at((0, tick)), _fmt(tick), offset=(-9, 0), anchor="end")
    f.note(at((hi_x, 0)), w["position"], offset=(8, 0), anchor="start")
    f.note(at((0, hi_y)), w["velocity"], offset=(8, 4), anchor="start")
    # the two pieces
    A, B, C = at((0, 0)), at(base), at(x0)
    f.arrow(A, B, "blue", width=2.4)
    if B[0] - A[0] > 70:
        f.label(((A[0] + B[0]) / 2, B[1] + (-13 if under else 13)), "c_1 v_1", "blue")
    else:  # a short piece: its name goes left of the origin, on the side of the axis that the states are not on
        f.label((A[0] - 8, B[1] + (14 if under else -14)), "c_1 v_1", "blue", anchor="end")
    f.arrow(B, C, "orange", width=2.4)
    mid = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    away = 1 if C[0] > B[0] else -1  # the name of the orange piece goes on its outer side
    f.label(mid, "c_2 v_2", "orange", offset=(away * 12, 16 if under else -16), anchor="start" if away > 0 else "end")
    # the states, frame by frame
    for i, s in enumerate(states):
        S = at(s)
        f.point(S, color="ink", r=4.2 if i == 0 else 3.2)
        if i == 0:
            f.label(S, "x_0", "ink", offset=(-away * 10, -12 if under else 12), anchor="end" if away > 0 else "start")
        elif i == 1 and math.hypot(S[0] - C[0], S[1] - C[1]) > 26:
            f.label(S, "x_1", "ink", offset=(-away * 10, -10 if under else 10), anchor="end" if away > 0 else "start")
    return f


def coasting(p, lang="en"):
    """Checkpoint 1, after: the position at every frame up to n, and the place where the object
    comes to rest (the blue piece, which never changes)."""
    w = WORDS[lang]
    d, F, V, Vinv, c, states = _track(p)
    positions = [s[0] for s in states]
    rest = c[0]
    lo, hi = min(positions[0], rest), max(positions[0], rest)
    room = max(1, math.ceil(0.12 * float(hi - lo)))
    lo, hi = max(0, math.floor(lo) - room), math.ceil(hi) + room
    return _strip(_rows(positions, w), lo, hi, w, mark=(rest, f"{w['rest']}: {_fmt(rest)}"), mark_color="blue",
                  axis_name=w["position"])


# ------------------------------------------------------------------ checkpoint 2: a camera that steers back

def steering(p, lang="en"):
    """Checkpoint 2: the first frames of an object that starts 100 pixels from the middle, at rest."""
    w = WORDS[lang]
    positions = [s[0] for s in _steer_states(p, 3)]
    return _strip(_rows(positions, w), -10, 110, w, mark=(0, w["middle"]), step_color="purple", axis_name=w["offset"])


def pulled_back(p, lang="en"):
    """Checkpoint 2, after: the same object up to frame n, where the first column of S^n puts it."""
    w = WORDS[lang]
    n = p["steer"]["n"]
    positions = [s[0] for s in _steer_states(p, n)]
    return _strip(_rows(positions, w), -10, 110, w, mark=(0, w["middle"]), step_color="purple", highlight=n,
                  axis_name=w["offset"])


# ------------------------------------------------------------------ checkpoint 3: a blur on a ring

def _shade(v):
    return grey(float(v), 12)


def three_pixels(p, lang="en"):
    """Checkpoint 3: the three pixels with their brightness, and a line that joins the two ends of
    the row: on the ring they are neighbours too."""
    w = WORDS[lang]
    x = p["blur"]["x"]
    cell, left, top = 62, 24, 46
    f = canvas(left * 2 + 3 * cell, top + cell + 32)
    for i, v in enumerate(x):
        f.swatch((left + i * cell, top), cell, _shade(v))
        f.label((left + (i + 0.5) * cell, top + cell / 2), str(v), "ink", upright=True)
        f.note((left + (i + 0.5) * cell, top + cell + 15), w["pixel"].format(i + 1))
    a, b, up = left + 0.5 * cell, left + 2.5 * cell, top - 22
    for s, e in (((a, top - 4), (a, up)), ((a, up), (b, up)), ((b, up), (b, top - 4))):
        f.segment(s, e, "gray", width=1.4, dashed=True)
    f.note(((a + b) / 2, up - 11), w["ring"])
    return f


def passes(p, lang="en"):
    """Checkpoint 3, after: the pixels pass by pass, each cell filled with its brightness, and their
    mean beside them, which never moves."""
    w = WORDS[lang]
    a, lam, mean, detail, rows = _blur(p)
    shown = [[_round(v) for v in r] + [_round(sum(r) / 3)] for r in rows]
    fills = {(i, j): _shade(rows[i][j]) for i in range(len(rows)) for j in range(3)}
    colors = {(i, 3): "blue" for i in range(len(rows))}
    cw, ch, left, top = 74, 36, 78, 30
    f = canvas(left + 4 * cw + 12, top + len(rows) * ch + 10)
    f.matrix(shown, at=(left, top), cell=(cw, ch), fills=fills, shade=1.0, colors=colors, brackets=False)
    for j in range(3):  # the words are written here: `heads` and `names` of a matrix are set as maths
        f.note((left + (j + 0.5) * cw, top - 14), w["pixel"].format(j + 1))
    f.note((left + 3.5 * cw, top - 14), w["mean"], "blue")
    for i in range(len(rows)):
        f.note((left - 12, top + (i + 0.5) * ch), w["start"] if i == 0 else w["pass"].format(i), anchor="end")
    return f


def _round(v):
    """A pixel value for a cell: whole when it is whole, else two decimals, a half rounded away from 0."""
    v = Fraction(v)
    cents = math.floor(abs(v) * 100 + Fraction(1, 2))
    return int(v) if v.denominator == 1 else f"{'−' if v < 0 else ''}{cents // 100}.{cents % 100:02d}"


# ------------------------------------------------------------------ checkpoint 4: a filter on two pixels

def first_pass(p, lang="en"):
    """Checkpoint 4: the start x0 and the pixels after one pass, M x0, as arrows."""
    M, xs, *_ = _power(p)
    x0, x1 = xs[0], xs[1]
    # (3, 0) and (0, 2) keep the names of the axes away from a start that lies on an axis
    x, y, s = fit([(0, 0), x0, x1, (3, 0), (0, 2)], 250, high=44, low=14)
    f = Plane(x, y, scale=s, pad=22)
    f.grid(tick_step(s))
    f.axes(names=("u", "v"))
    f.numbers(tick_step(s))
    f.vector(x0, "blue")
    f.vector(x1, "purple")
    segments = [((0, 0), x0), ((0, 0), x1)]
    f.label(x0, "x_0", "blue", **f.place(x0, "x_0", avoid=segments))
    f.label(x1, "Mx_0", "purple", **f.place(x1, "Mx_0", avoid=segments))
    return f


def turning(p, lang="en"):
    """Checkpoint 4, after: x0, M x0, M^2 x0 and M^3 x0, each scaled to length 1, and the line of the
    eigenvector q1 that they turn towards."""
    M, xs, trace, det, e1, e2 = _power(p)
    units = []
    for v in xs[:4]:
        size = math.hypot(*v)
        units.append((v[0] / size, v[1] / size))
    q = (M[0][1], e1 - M[0][0])  # (M - e1 I) q = 0, from the first row
    size = math.hypot(*q)
    q = (q[0] / size, q[1] / size)
    f = Plane(x=(-1.75, 1.75), y=(-1.75, 1.75), scale=82, pad=10)
    f.axes(names=("u", "v"))
    circle = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 4)]
    f.polygon(circle, "gray", opacity=0, width=1.2)
    f.segment((-1.4 * q[0], -1.4 * q[1]), (1.4 * q[0], 1.4 * q[1]), "gray", width=1.4, dashed=True)
    side = 1 if units[3][0] * q[0] + units[3][1] * q[1] > 0 else -1
    f.label((side * 1.52 * q[0], side * 1.52 * q[1]), "q_1", "gray")
    colors = ["blue", "purple", "purple", "green"]
    names = ["x_0", "x_1", "x_2", "x_3"]
    # the names stand outside the circle, each on its own ray; two rays closer than 13 degrees are
    # moved apart, all of them keep clear of the ray of q1, and none stands on an axis (the names of
    # the axes are further out)
    angles = [math.degrees(math.atan2(u[1], u[0])) for u in units]
    q_angle = math.degrees(math.atan2(side * q[1], side * q[0]))
    spots = _off_axes(_spread(angles, [q_angle], 13), [q_angle])
    for u, c, name, angle in zip(units, colors, names, spots):
        f.vector(u, c, width=2.4 if c == "green" else 1.9)
        r = math.radians(angle)
        f.label((1.22 * math.cos(r), 1.22 * math.sin(r)), name, c)
    return f


def _off_axes(angles, fixed):
    """The angles, each one within 5 degrees of an axis moved to 9 degrees from it, on the side with
    more room."""
    out = list(angles)
    for i, angle in enumerate(out):
        axis = round(angle / 90) * 90
        if abs(angle - axis) < 5:
            others = out[:i] + out[i + 1:] + list(fixed)
            out[i] = max((axis + 9, axis - 9), key=lambda a: min(abs((o - a + 180) % 360 - 180) for o in others))
    return out


def _spread(angles, fixed, gap):
    """The angles moved apart until any two are at least `gap` degrees from each other, and from the
    `fixed` ones (names that are placed already), which stay where they are."""
    out = list(angles) + list(fixed)
    free = len(angles)
    for _ in range(80):
        moved = False
        for i in range(free):
            for j in range(i + 1, len(out)):
                diff = (out[j] - out[i] + 180) % 360 - 180
                if abs(diff) < gap:
                    push = (gap - abs(diff)) / 2 + 0.2
                    sign = 1 if diff >= 0 else -1
                    if j < free:
                        out[i] -= sign * push
                        out[j] += sign * push
                    else:
                        out[i] -= sign * 2 * push
                    moved = True
        if not moved:
            break
    return out[:free]
