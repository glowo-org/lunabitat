"""Variants of vectors-gate (F-011): one triangle A, B, C in space per attempt, and four questions on it.

    checkpoint 1   P = A + s (B - A) + t (C - A). mode "forward" (even indices): s and t are given,
                   P is asked. mode "reverse" (odd indices): P is given, s and t are asked.
    checkpoint 2   the angle of the triangle at the vertex `angle_at`, in degrees.
    checkpoint 3   the height from the vertex `height_from`: its foot on the line through the other
                   two vertices (`side`), and its length.
    checkpoint 4   the unit normal of the triangle's plane on the side of the camera E, and the area.

What varies: the triangle, s and t, the camera; the direction of checkpoint 1 (index % 2); the
vertex of checkpoint 2 (index % 3) and the vertex of checkpoint 3 ((index // 3) % 3), so the nine
pairs of vertices and the two directions all take their share of the 30 variants.

A draw is kept only when nothing is degenerate and every classic mistake changes its field by
MARGIN at least, far over the form's tolerance. The rules are written out in `_triangle`,
`_angle_facts`, `_height_facts`, `_camera` and `_point`, each naming the wrong answer it is there for. This file reads
no other file of the problem, so a wrong answer added later never re-draws a variant (verify then
says whether a rule is missing).

The 30 variants are drawn together, in index order from one fixed seed, so that no two of them
share a triangle up to a rigid motion (the three squared side lengths), an area, the cosine of the
asked angle, a height, the place of the foot along its side, or the pair s, t.

The parameters under `show` are worked values for the after pages; the briefs never use them, and
each ref.py computes its answer from the givens.
"""

import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261214
MARGIN = 0.05              # a wrong value must miss by this much; the form's tolerance is 1e-4
LOW, HIGH = -3, 5          # coordinates of the vertices
MAX_EDGE = 5               # largest entry of an edge, in absolute value
MAX_EDGE2 = 30             # largest squared length of an edge
MAX_CROSS = 9              # largest entry of (B - A) x (C - A), in absolute value
MIN_ANGLE = 20.0           # no angle of the triangle is smaller, in degrees: no sliver
ANGLE_GAP = 3.0            # two angles of the triangle never differ by less, in degrees
MAX_FOOT_DEN = 15          # the foot is X + kappa (Y - X): largest denominator of kappa
CAMERA_LOW, CAMERA_HIGH = -6, 9
MAX_POINT = 12             # largest coordinate of P, in absolute value
NICE_COS2 = {Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)}   # 60, 45, 30 degrees and their supplements
# the triangle of the worked example in cross-product-lines, which this gate must not repeat
PRACTICE_EXAMPLE = [[1, 0, 1], [2, 2, 1], [1, 2, 2]]

# s and t: halves (in one variant) or thirds (in another) between -3 and 3, whole numbers among
# them, never 0 (P would be on an edge through A) or 1 (one whole edge). A pair has two different
# sizes (so s is never t) and is never two whole numbers.
COEFFS = {q: sorted({Fraction(n, q) for n in range(-3 * q, 3 * q + 1)} - {Fraction(0), Fraction(1)}) for q in (2, 3)}
# s + t is never 1: P would then be s B + t C, on the line BC, and a learner who takes the points
# themselves for the edges (wa_points_as_edges) would get it right
PAIRS = {q: [(s, t) for s in c for t in c
             if abs(s) != abs(t) and (s.denominator, t.denominator) != (1, 1) and s + t != 1]
         for q, c in COEFFS.items()}
# the normal of the worked example in cross-product-lines, (2, -1, 2) / 3, which no variant repeats
PRACTICE_NORMAL = [2, -1, 2]


# ------------------------------------------------------------------ helpers

def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _sub(a, b):
    return [x - y for x, y in zip(a, b)]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _sqrt_parts(k: int) -> tuple[int, int]:
    """k = s*s*r with r square-free, so sqrt(k) = s sqrt(r)."""
    s, r, f = 1, k, 2
    while f * f <= r:
        while r % (f * f) == 0:
            r //= f * f
            s *= f
        f += 1
    return s, r


def _frac_tex(x) -> str:
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ("-" if x < 0 else "") + rf"\tfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def _root_tex(q) -> str:
    """sqrt(q) for a positive fraction q, rationalised: sqrt(p/d) = sqrt(p d) / d, squares taken out."""
    q = Fraction(q)
    sq, r = _sqrt_parts(q.numerator * q.denominator)
    coef = Fraction(sq, q.denominator)
    if r == 1:
        return _frac_tex(coef)
    top = (str(coef.numerator) if coef.numerator > 1 else "") + rf"\sqrt{{{r}}}"
    return top if coef.denominator == 1 else rf"\tfrac{{{top}}}{{{coef.denominator}}}"


def _half_root_tex(k: int) -> str:
    """sqrt(k) / 2 in LaTeX."""
    s, r = _sqrt_parts(k)
    if r == 1:
        return _frac_tex(Fraction(s, 2))
    if s % 2 == 0:
        return (str(s // 2) if s > 2 else "") + rf"\sqrt{{{r}}}"
    return rf"\tfrac{{{s if s > 1 else ''}\sqrt{{{r}}}}}{{2}}"


def _over_root_tex(num: int, k: int) -> str:
    """num / sqrt(k) in LaTeX, with what cancels cancelled."""
    s, r = _sqrt_parts(k)
    if r == 1:
        return _frac_tex(Fraction(num, s))
    g = math.gcd(num, s)
    top, bottom = abs(num) // g, s // g
    root = (str(bottom) if bottom > 1 else "") + rf"\sqrt{{{r}}}"
    return ("-" if num < 0 else "") + rf"\tfrac{{{top}}}{{{root}}}"


def _angle(u, v) -> float:
    """The angle between two arrows, in degrees."""
    return math.degrees(math.acos(_dot(u, v) / math.sqrt(_dot(u, u) * _dot(v, v))))


# ------------------------------------------------------------------ the triangle

def _triangle(rng):
    """Three vertices, or None when the draw is not kept."""
    pts = [[int(x) for x in rng.integers(LOW, HIGH + 1, size=3)] for _ in range(3)]
    A, B, C = pts
    # no vertex at the origin: a point given as an arrow, without the vertex the arrow starts from,
    # is then always another point (wa_foot_as_arrow of checkpoint 3, wa_forgets_a of checkpoint 1)
    if not all(any(v) for v in pts) or pts == PRACTICE_EXAMPLE:
        return None
    edges = [_sub(B, A), _sub(C, A), _sub(C, B)]
    if any(max(map(abs, e)) > MAX_EDGE or _dot(e, e) > MAX_EDGE2 for e in edges):
        return None
    c = _cross(edges[0], edges[1])
    # every entry of the cross product nonzero and small: any two coordinate equations of
    # checkpoint 1 decide s and t, and a sign slipped in one entry of the product gives another
    # direction (wa_middle_sign). The area is then at least sqrt(3)/2, and the product is never of
    # length 1 (wa_not_unit) nor of length 0 (wa_missing_half).
    if 0 in c or max(map(abs, c)) > MAX_CROSS or not any(_cross(c, PRACTICE_NORMAL)):
        return None
    # the angles at A, B, C: none right (the foot of a height is then never a vertex, and the
    # supplement of an angle never the angle), none small, no two close (wa_wrong_vertex)
    arrows = {"A": (edges[0], edges[1]), "B": (_sub(A, B), edges[2]), "C": (_sub(A, C), _sub(B, C))}
    if any(_dot(u, v) == 0 for u, v in arrows.values()):
        return None
    angles = {name: _angle(u, v) for name, (u, v) in arrows.items()}
    values = sorted(angles.values())
    if values[0] < MIN_ANGLE or min(values[1] - values[0], values[2] - values[1]) < ANGLE_GAP:
        return None
    return {"A": A, "B": B, "C": C, "cross": c, "k": _dot(c, c), "arrows": arrows, "angles": angles,
            "edge2": tuple(sorted(_dot(e, e) for e in edges))}


# ------------------------------------------------------------------ checkpoint 2

def _angle_facts(tri, at: str):
    """The angle at the vertex `at`. Its wrong answers and why each fails on every draw kept:
    wa_radians          the angle is at least MIN_ANGLE degrees, and in radians it is under 3.15;
    wa_wrong_vertex     the angle at the next vertex differs by ANGLE_GAP at least (_triangle);
    wa_head_to_tail     gives 180 - angle, and no angle is within MARGIN of 90 (rule below);
    wa_squared_lengths  divides the dot product by the squared lengths (rule below)."""
    u, v = tri["arrows"][at]
    dot, uu, vv = _dot(u, v), _dot(u, u), _dot(v, v)
    theta = tri["angles"][at]
    if abs(180 - 2 * theta) < MARGIN:
        return None
    if abs(math.degrees(math.acos(dot / (uu * vv))) - theta) < MARGIN:
        return None
    cos2 = Fraction(dot * dot, uu * vv)
    if cos2 in NICE_COS2:      # not an angle a learner could have guessed from the usual list
        return None
    cos_tex = ("-" if dot < 0 else "") + rf"\frac{{{abs(dot)}}}{{{_root_tex(uu)} \cdot {_root_tex(vv)}}}"
    return {"others": [n for n in "ABC" if n != at], "u": u, "v": v, "dot": dot, "cos_tex": cos_tex,
            "theta": round(theta, 2), "outside": round(180 - theta, 2), "key": (dot > 0, cos2)}


# ------------------------------------------------------------------ checkpoint 3

def _far(a, b) -> bool:
    """Whether two points differ by MARGIN at least in some coordinate."""
    return max(abs(x - y) for x, y in zip(a, b)) >= MARGIN


def _height_facts(tri, at: str):
    """The height from the vertex `at` onto the line through the other two, X and Y (in the order
    of the alphabet). With d = Y - X and w = V - X the foot is X + kappa d, kappa = w.d / d.d.
    Its wrong answers, each checked below from both ends of the side, whichever a learner starts from:
    wa_divide_by_norm        w.d / ||d|| for kappa: the foot slides along the line;
    wa_foot_as_arrow         kappa d without the X it starts from: no vertex is the origin (_triangle);
    wa_line_through_origin   projects V itself onto d, as if the line passed through the origin;
    wa_swapped_roles         projects d onto w: a point of the line through X and V;
    wa_distance_to_a_vertex  the distance from V to X instead of to the foot;
    wa_length_along          the length from X to the foot instead of from the foot to V."""
    X_name, Y_name = (n for n in "ABC" if n != at)
    V, X, Y = tri[at], tri[X_name], tri[Y_name]
    d = _sub(Y, X)
    dd = _dot(d, d)
    kappa = Fraction(_dot(_sub(V, X), d), dd)
    if kappa.denominator > MAX_FOOT_DEN:
        return None
    foot = [x + kappa * e for x, e in zip(X, d)]
    h2 = Fraction(tri["k"], dd)          # height = ||cross|| / ||side||
    assert h2 == _dot(_sub(V, foot), _sub(V, foot))
    h = math.sqrt(h2)
    if not _far([_dot(V, d) / dd * e for e in d], foot):                 # wa_line_through_origin
        return None
    for start, end in ((X, Y), (Y, X)):
        e, w = _sub(end, start), _sub(V, start)
        we, ww = _dot(w, e), _dot(w, w)
        if not _far([x + we / math.sqrt(dd) * y for x, y in zip(start, e)], foot):   # wa_divide_by_norm
            return None
        if not _far([x + we / ww * y for x, y in zip(start, w)], foot):               # wa_swapped_roles
            return None
        if abs(math.sqrt(ww) - h) < MARGIN:                                           # wa_distance_to_a_vertex
            return None
        if abs(abs(we) / math.sqrt(dd) - h) < MARGIN:                                 # wa_length_along
            return None
    w = _sub(V, X)
    return {"side": [X_name, Y_name], "d": d, "w": w, "dd": dd, "wd": _dot(w, d),
            "kappa_tex": _frac_tex(kappa), "foot_tex": [_frac_tex(x) for x in foot],
            "step_tex": ("- " if kappa < 0 else "+ ") + _frac_tex(abs(kappa)) + r"\, d",
            "h_tex": _root_tex(h2), "base_tex": _root_tex(dd),
            # where the foot lies: between X and Y, or on the line beyond one of them
            "beyond": "" if 0 < kappa < 1 else (X_name if kappa < 0 else Y_name),
            "key_h": h2, "key_kappa": min(kappa, 1 - kappa)}


# ------------------------------------------------------------------ checkpoint 4

def _camera(rng, tri):
    """A camera E off the triangle's plane. Its wrong answers and why each fails on every draw kept:
    wa_away_from_camera  crosses the edges in the order of the letters, (B - A) x (C - A), and never
                         looks at the camera: E is always on the other side of that product (rule
                         below), so this is the normal that faces away;
    wa_not_unit          the product has a length of sqrt(3) at least (_triangle);
    wa_middle_sign       no entry of the product is 0 (_triangle), so flipping the middle one gives
                         another direction, whichever way it is then turned;
    wa_missing_half      the area is not 0;
    wa_camera_from_origin  tests the product against E instead of E - A, as if the camera point were
                         an arrow from the origin: c . E > 0 (rule below), so it keeps the product,
                         which faces away."""
    E = [int(x) for x in rng.integers(CAMERA_LOW, CAMERA_HIGH + 1, size=3)]
    c, A = tri["cross"], tri["A"]
    facing = _dot(c, _sub(E, A))
    # (B - A) x (C - A) points away from the camera, and the camera is at least 1 from the plane
    if facing >= 0 or facing * facing < tri["k"] or E in (tri["A"], tri["B"], tri["C"]):
        return None
    if _dot(c, E) <= 0:
        return None
    # the camera test still has an answer for a product with a slipped middle sign
    if _dot([c[0], -c[1], c[2]], _sub(E, A)) == 0:
        return None
    return {"E": E, "facing": facing}


# ------------------------------------------------------------------ checkpoint 1

def _point(rng, tri):
    """s, t and P = A + s (B - A) + t (C - A). Its wrong answers and why each fails on every draw kept:
    wa_swapped_coefficients  s is never t, and B - A is never C - A: the swapped point, and the
                             swapped pair, are others (margin checked below);
    wa_forgets_a             forward, it gives P - A, and A is not the origin. Reverse, it solves
                             s (B - A) + t (C - A) = P from two coordinates: checked below for each
                             pair of coordinates a learner may pick;
    wa_points_as_edges       takes B and C for the edges. Forward, s B + t C is P minus (1 - s - t) A,
                             and s + t is never 1 (PAIRS) while A is not the origin. Reverse, it solves
                             s B + t C = P from two coordinates: checked below for each pair."""
    pairs = PAIRS[int(rng.choice([2, 3]))]
    s, t = pairs[int(rng.integers(len(pairs)))]
    A, e1, e2 = tri["A"], *tri["arrows"]["A"]
    P = [a + s * x + t * y for a, x, y in zip(A, e1, e2)]
    if max(abs(x) for x in P) > MAX_POINT:
        return None
    if abs(s - t) * max(abs(x - y) for x, y in zip(e1, e2)) < MARGIN:
        return None
    for i, j in ((0, 1), (0, 2), (1, 2)):
        det = e1[i] * e2[j] - e1[j] * e2[i]          # an entry of the cross product, never 0
        ds = Fraction(A[i] * e2[j] - A[j] * e2[i], det)
        dt = Fraction(e1[i] * A[j] - e1[j] * A[i], det)
        if max(abs(ds), abs(dt)) < MARGIN:
            return None
        B, C = tri["B"], tri["C"]
        det_bc = B[i] * C[j] - B[j] * C[i]
        if det_bc:  # the pair of coordinates a learner of wa_points_as_edges may solve
            s2 = Fraction(P[i] * C[j] - P[j] * C[i], 1) / det_bc
            t2 = Fraction(B[i] * P[j] - B[j] * P[i], 1) / det_bc
            if max(abs(s2 - s), abs(t2 - t)) < MARGIN:
                return None
    return {"s": s, "t": t, "P": P}


# ------------------------------------------------------------------ one variant, all variants

def _draw(rng, index: int, seen: set):
    mode = "forward" if index % 2 == 0 else "reverse"
    angle_at = "ABC"[index % 3]
    height_from = "ABC"[(index // 3) % 3]
    while True:
        tri = _triangle(rng)
        if tri is None:
            continue
        ang = _angle_facts(tri, angle_at)
        hgt = ang and _height_facts(tri, height_from)
        cam = hgt and _camera(rng, tri)
        pt = cam and _point(rng, tri)
        if not pt:
            continue
        keys = {("triangle", tri["edge2"]), ("area", tri["k"]), ("angle", ang["key"]),
                ("height", hgt["key_h"]), ("foot", hgt["key_kappa"]), ("pair", frozenset((pt["s"], pt["t"])))}
        if keys & seen:
            continue
        seen |= keys

        c, k = tri["cross"], tri["k"]
        s, t, P = pt["s"], pt["t"], pt["P"]
        return {
            "A": tri["A"], "B": tri["B"], "C": tri["C"],
            # checkpoint 1: fractions as [numerator, denominator]. In reverse mode s and t are the
            # answer: no brief or label shows them there, and ref.py solves for them from P
            "mode": mode,
            "s": [s.numerator, s.denominator], "t": [t.numerator, t.denominator],
            "P": [[x.numerator, x.denominator] for x in P],
            "s_tex": _frac_tex(s), "t_tex": _frac_tex(t), "P_tex": [_frac_tex(x) for x in P],
            # checkpoint 2
            "angle_at": angle_at,
            # checkpoint 3
            "height_from": height_from, "side": hgt["side"],
            # checkpoint 4
            "E": cam["E"],
            # worked values, for the after pages only
            "show": {
                "e1": tri["arrows"]["A"][0], "e2": tri["arrows"]["A"][1],
                "others": ang["others"], "u": ang["u"], "v": ang["v"], "dot": ang["dot"],
                "cos_tex": ang["cos_tex"],
                "theta": ang["theta"], "outside": ang["outside"],
                "d": hgt["d"], "w": hgt["w"], "wd": hgt["wd"], "dd": hgt["dd"],
                "kappa_tex": hgt["kappa_tex"], "step_tex": hgt["step_tex"],
                "foot_tex": hgt["foot_tex"], "h_tex": hgt["h_tex"],
                "base_tex": hgt["base_tex"], "beyond": hgt["beyond"],
                "cross": c, "norm_tex": _root_tex(k), "area_tex": _half_root_tex(k),
                "to_camera": _sub(cam["E"], tri["A"]), "facing": cam["facing"],
                "n_tex": [_over_root_tex(-x, k) for x in c],
            },
        }


_ALL = None


def make(rng, index):
    """All the variants are drawn together (see the docstring), so `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [_draw(draw, i, seen) for i in range(COUNT)]
    return _ALL[index]
