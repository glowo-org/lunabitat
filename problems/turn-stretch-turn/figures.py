"""Figures of turn-stretch-turn (D-020), and the numbers its pages show (`show`).

One colour for one role on every page. Blue is e_1 and where a matrix sends it (its first column),
orange e_2 and the second column, teal e_3 and the third (checkpoint 4): the house colours of
*Where the Basis Lands*, and those of the linear-map widget. Green is the direction that is stretched
most and what becomes of it (v_1, sigma_1 u_1, u_1); purple the direction that is stretched least
(v_2, sigma_2 u_2, u_2). Gray is the unit circle, the ellipse it becomes, the letter F that shows a
flip, and every guide; only the widget draws the ellipse in its own purple. Ink is the direction a
camera loses (v_3), and the unit circle where it lies on the gray ellipse (after checkpoint 1).

Briefs draw the givens only. Checkpoint 1: the columns and the unit circle, never the ellipse.
Checkpoint 2: twelve unit steps and their images, with no singular vector among them and no half-axis
marked. Checkpoint 3: the directions and the factors of the three steps as they are told, never the
warp itself. Checkpoint 4: the three axes of space and their drawings, neither the ellipse nor the
lost direction.

The picture of space in checkpoint 4 is seen from the camera's side of the scene. With x to the
right and y up in the image, a camera whose image is P X stands on the side of r_1 x r_2 (the cross
product of the rows of P) and looks back along it: P = [[1, 0, 0], [0, 1, 0]] is the view from above,
from +z. Seen from that side, the circle of unit steps at a right angle to v_3 turns the same way as
the ellipse that P draws of it (v_1 to v_2 as u_1 to u_2); from the other side it would be a mirror
image. Every variant has r_1 x r_2 pointing to the front and up (variants.py), so a textbook
picture, x towards the reader and z up, can stand there; `_camera_view` picks it. The lost direction
is drawn as a whole line, without a head.

The fixed example of the overview (OVERVIEW) has decimals: no variant has them.
"""
import math

from draw import Plane, Space, Widget, fit, row, tick_step

OVERVIEW = [[1.3, 0.8], [-0.5, 1.1]]  # a warp between two views, as a program would print it
F_SHAPE = [[0.2, 0.1], [0.2, 0.9], [0.8, 0.9], [0.8, 0.7], [0.4, 0.7], [0.4, 0.58], [0.7, 0.58], [0.7, 0.4],
           [0.4, 0.4], [0.4, 0.1]]  # a letter F inside the unit square: it shows a flip
FAINT = {"blue": "#a9c1f5", "orange": "#f6b896", "teal": "#8fd0c8"}
RING = [[round(math.cos(math.radians(5 * k)), 4), round(math.sin(math.radians(5 * k)), 4)] for k in range(72)]


# ---- numbers

def _apply(M, v):
    return [sum(m * t for m, t in zip(r, v)) for r in M]


def _columns(M):
    return [[r[c] for r in M] for c in range(len(M[0]))]


def _transpose(M):
    return [list(r) for r in zip(*M)]


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _unit(v):
    size = math.sqrt(_dot(v, v))
    return [x / size for x in v]


def _primitive(v):
    g = math.gcd(*v)
    return [x // g for x in v]


def _lead_positive(v):
    return [-x for x in v] if v[0] < 0 else list(v)


def _symmetric_eig(a, b, d):
    """The whole eigenvalues l1 > l2 of [[a, b], [b, d]] (b not 0), and a whole eigenvector of each,
    without a common factor and with a positive first entry."""
    trace, det = a + d, a * d - b * b
    root = math.isqrt(trace * trace - 4 * det)
    l1, l2 = (trace + root) // 2, (trace - root) // 2
    return (l1, l2), _lead_positive(_primitive([b, l1 - a])), _lead_positive(_primitive([b, l2 - a]))


def _warp(A):
    """The singular values and vectors of the 2x2 matrix A of a variant, in whole numbers: s1 > s2, the
    whole vectors v1 and v2 (v2 is v1 turned a quarter turn to the left) with n = |v1|^2, and t1 = A v1,
    t2 = A v2, so that the half-axes are t1 / sqrt(n) and t2 / sqrt(n)."""
    (a, b), (c, d) = A
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d
    (l1, l2), v1, _ = _symmetric_eig(g11, g12, g22)
    v2 = [-v1[1], v1[0]]
    return {"G": [[g11, g12], [g12, g22]], "l": (l1, l2), "s": (math.isqrt(l1), math.isqrt(l2)),
            "v1": v1, "v2": v2, "n": _dot(v1, v1), "t1": _apply(A, v1), "t2": _apply(A, v2)}


def _steps(st):
    """The three steps of checkpoint 3 as matrices: V and U with whole entries, to be divided by sqrt(nv)
    and sqrt(nu), and B = U S V^T / k with k = sqrt(nu nv), a whole number."""
    V, U = _transpose([st["v1"], st["v2"]]), _transpose([st["u1"], st["u2"]])
    S = [[st["sigma"][0], 0], [0, st["sigma"][1]]]
    nv, nu = _dot(st["v1"], st["v1"]), _dot(st["u1"], st["u1"])
    k = math.isqrt(nu * nv)
    SVt = _mul(S, _transpose(V))
    kB = _mul(U, SVt)
    return {"V": V, "U": U, "S": S, "nv": nv, "nu": nu, "k": k, "SVt": SVt, "kB": kB,
            "B": [[x // k for x in r] for r in kB]}


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _camera(P):
    """The 2x3 matrix P of a variant in whole numbers: P P^T, its eigenvalues l1 > l2 (the squared
    singular values), the image directions u1 and u2, the lost direction (the cross product of the
    rows), and the directions of space v1 = P^T u1 and v2 = P^T u2 that are drawn along u1 and u2."""
    r1, r2 = P
    a, b, d = _dot(r1, r1), _dot(r1, r2), _dot(r2, r2)
    l, u1, u2 = _symmetric_eig(a, b, d)
    cross = _cross(r1, r2)
    return {"PPt": [[a, b], [b, d]], "l": l, "u1": u1, "u2": u2, "cross": cross, "look": _primitive(cross),
            "v1": _apply(_transpose(P), u1), "v2": _apply(_transpose(P), u2)}


# ---- LaTeX

def _root(n: int) -> str:
    r = math.isqrt(n)
    return str(r) if r * r == n else rf"\sqrt{{{n}}}"


def _column(v) -> str:
    return r"\begin{bmatrix} " + r" \\ ".join(str(int(t)) for t in v) + r" \end{bmatrix}"


def _matrix(M) -> str:
    return r"\begin{bmatrix} " + r" \\ ".join(" & ".join(str(int(t)) for t in r) for r in M) + r" \end{bmatrix}"


def _over_root(n: int, body: str) -> str:
    """`body` divided by sqrt(n), written as a factor in front."""
    return rf"\frac{{1}}{{{_root(n)}}} {body}"



def _pair(v) -> str:
    return "(" + ", ".join(str(t) for t in v) + ")"


def _poly(trace: int, det: int) -> str:
    """lambda^2 - trace lambda + det, with its signs."""
    mid = "" if trace == 0 else (" - " if trace > 0 else " + ") + (str(abs(trace)) if abs(trace) != 1 else "") + r"\lambda"
    end = "" if det == 0 else (" + " if det > 0 else " - ") + str(abs(det))
    return r"\lambda^2" + mid + end


# ---- drawing helpers

def _circle(f, r, color="gray", opacity=0.0, width=1.4, dashed=False):
    f.ellipse((0, 0), (r, 0), (0, r), color, opacity, width, dashed)
    return f


def _disc(r: float, room: float, high: float, pad: float = 20, grid: bool = True, clear: float = 0):
    """A square plane that holds the circle of radius r about the origin, with one unit of margin, or
    `clear` pixels of it where names are written past the ends of arrows."""
    R = math.ceil(r) + 1
    s = min(high, room / (2 * R))
    if clear > s:
        R = math.ceil(r + clear / s)
        s = min(high, room / (2 * R))
    f = Plane((-R, R), (-R, R), scale=s, pad=pad)
    if grid:
        step = tick_step(s)
        f.grid(step).axes()
        f.numbers(step)
    return f


def _unit_plane(scale: float = 62, numbers: bool = True, reach: float = 1.5):
    """The plane around the unit circle, large enough to read."""
    f = Plane((-reach, reach), (-reach, reach), scale=scale, pad=20)
    f.grid().axes()
    if numbers:
        f.numbers()
    return f


def _pair_arrows(f, a, b, names, outline=(), inside=()):
    """The two arrows of a singular pair, green and purple, with their names and the right angle between
    them. `outline` is what the names keep clear of, `inside` a shape they stay out of."""
    arrows = [((0, 0), a), ((0, 0), b)]
    f.right_angle((0, 0), a, b, size=8)
    f.arrow((0, 0), a, "green", width=2.6).arrow((0, 0), b, "purple", width=2.6)
    for at, name, colour in ((a, names[0], "green"), (b, names[1], "purple")):
        wide = name.replace(r"\sigma", "s")  # `place` measures a name by its letters: a Greek letter is one
        f.label(at, name, colour, **f.place(at, wide, arrows + list(outline), inside=inside))


# ---- the overview

def two_views(p):
    """A patch with a round region and a letter in the first view, and what the warp OVERVIEW makes of it."""
    letter = [(2 * x - 1, 2 * y - 1) for x, y in F_SHAPE]
    panels = []
    for M in (None, OVERVIEW):
        f = Plane(x=(-4, 4), y=(-4, 4), scale=24, pad=12)
        if M:
            f.grid_image(M)
        else:
            f.grid()
        f.axes()
        c1, c2 = _columns(M) if M else ([1, 0], [0, 1])
        f.ellipse((0, 0), [2 * t for t in c1], [2 * t for t in c2], "gray", opacity=0.16, width=1.8)
        f.polygon([_apply(M, q) if M else q for q in letter], "gray", opacity=0.3, width=1.2)
        panels.append(f)
    return row(*panels, between="→", gap=44)


# ---- checkpoint 1: the most and the least a warp stretches

def your_columns(p):
    """The unit circle with e_1 and e_2, and the two columns of the variant's A. No ellipse: its
    half-axes are what the fields ask for."""
    a1, a2 = _columns(p["A"])
    x, y, s = fit([a1, a2, (-1, -1), (1, 1)], room=290, high=34, low=14, clear=26)
    f = Plane(x, y, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes()
    f.numbers(step)
    _circle(f, 1, "gray", opacity=0.12, width=1.6)
    f.vector([1, 0], FAINT["blue"], width=2.4).vector([0, 1], FAINT["orange"], width=2.4)
    f.vector(a1, "blue", width=2.6).vector(a2, "orange", width=2.6)
    keep = [((0, 0), a1), ((0, 0), a2)] + Plane.ellipse_segments((0, 0), (1, 0), (0, 1))
    f.label(a1, "Ae_1", "blue", **f.place(a1, "Ae_1", keep))
    f.label(a2, "Ae_2", "orange", **f.place(a2, "Ae_2", keep))
    return f


def between_circles(p):
    """The unit circle, the ellipse the variant's A makes of it, and the circles of radius sigma_1 and
    sigma_2 that hold it between them. Neither a half-axis nor a singular vector is marked."""
    w = _warp(p["A"])
    s1, s2 = w["s"]
    a1, a2 = _columns(p["A"])
    f = _disc(s1, room=300, high=26)
    f.ellipse((0, 0), a1, a2, "gray", opacity=0.2, width=1.8)
    _circle(f, s1, "gray", dashed=True)
    _circle(f, s2, "gray", dashed=True)
    _circle(f, 1, "ink", width=1.4)
    return f


# ---- checkpoint 2: where the circle goes

def unit_steps(p):
    """Twelve unit steps, e_1 and e_2 among them, and where the variant's A sends each one."""
    A = p["A"]
    s1 = _warp(A)["s"][0]
    left = _unit_plane()
    right = _disc(s1, room=290, high=24)
    _circle(left, 1, "gray", opacity=0.12, width=1.6)
    right.ellipse((0, 0), *_columns(A), "gray", opacity=0.12, width=1.6)
    for k in range(12):  # every 30 degrees: no variant's v_1 or v_2 is among them (they lie along (1, 1), (1, 2), (1, 3), (2, 3))
        x = (math.cos(math.radians(30 * k)), math.sin(math.radians(30 * k)))
        colour, width = ("blue", 2.4) if k == 0 else ("orange", 2.4) if k == 3 else ("gray", 1.1)
        left.arrow((0, 0), x, colour, width=width)
        right.arrow((0, 0), _apply(A, x), colour, width=width)
    return row(left, right, between="→", gap=40)


def axes_found(p):
    """The answer of checkpoint 2: v_1 and v_2 on the unit circle, and the half-axes A v_1 and A v_2 of
    the ellipse (the page names u_1 and u_2 only below the figure)."""
    A = p["A"]
    w = _warp(A)
    v1, v2 = _unit(w["v1"]), _unit(w["v2"])
    left = _unit_plane()
    _circle(left, 1, "gray", opacity=0.12, width=1.6)
    _pair_arrows(left, v1, v2, ("v_1", "v_2"), Plane.ellipse_segments((0, 0), (1, 0), (0, 1)))
    right = _disc(w["s"][0], room=290, high=24)
    a1, a2 = _apply(A, v1), _apply(A, v2)
    right.ellipse((0, 0), a1, a2, "gray", opacity=0.12, width=1.6)
    _pair_arrows(right, a1, a2, ("Av_1", "Av_2"), Plane.ellipse_segments((0, 0), a1, a2),
                 inside=[Plane.ellipse_points((0, 0), a1, a2, 36)])
    return row(left, right, between="→", gap=40)


def drag_the_warp(p, lang="en"):
    """The variant's A to hold: drag the two columns and watch the ellipse that the unit circle becomes."""
    A = p["A"]
    a1, a2 = _columns(A)
    reach = max(8, _warp(A)["s"][0] + 1)
    f = Plane(x=(-reach, reach), y=(-reach, reach), scale=170 / reach, pad=2)
    f.grid().grid_image(A).axes()
    f.ellipse((0, 0), a1, a2, "purple", opacity=0.18)
    f.vector(a1, "blue", width=2.6).vector(a2, "orange", width=2.6)
    return Widget("linear-map", {"matrix": A, "range": reach, "snap": 1, "shape": RING,
                                 "names": ["Ae_1", "Ae_2"], "readout": ["matrix"], "flip": False}, f, lang)


# ---- checkpoint 3: from the three steps to the matrix

def _heading(v) -> float:
    return math.degrees(math.atan2(v[1], v[0]))


def three_steps(p):
    """The three steps as they are told: v_1 and v_2 with the turn that takes v_1 to e_1; the stretch
    along the axes; u_1 and u_2, with the turn that takes e_1 to u_1 when the step is a turn alone. Each picture
    is one step on its own, so no arrow leads from one to the next."""
    st = p["steps"]
    s1, s2 = st["sigma"]
    v1, v2, u1, u2 = (_unit(st[k]) for k in ("v1", "v2", "u1", "u2"))
    circle = Plane.ellipse_segments((0, 0), (1, 0), (0, 1))

    first = _unit_plane(scale=46, numbers=False, reach=1.75)
    _circle(first, 1, "gray", opacity=0.12, width=1.6)
    arc = Plane.arc_segments((0, 0), 1.25, _heading(v1), 0)
    if abs(_heading(v1)) > 12:
        first.turn_arrow((0, 0), 1.25, _heading(v1), 0, "gray")
    _pair_arrows(first, v1, v2, ("v_1", "v_2"), circle + arc)

    R = s1 + 1
    s = min(20, 250 / (2 * R))
    top = max(s2 + 1, math.ceil(40 / s))
    second = Plane((-R, R), (-top, top), scale=s, pad=20)
    second.axes()
    second.ellipse((0, 0), (s1, 0), (0, s2), "gray", opacity=0.12, width=1.6)
    _circle(second, 1, "gray", width=1.2, dashed=True)
    second.arrow((0, 0), (s1, 0), "blue", width=2.4).arrow((0, 0), (0, s2), "orange", width=2.4)
    shape = Plane.ellipse_points((0, 0), (s1, 0), (0, s2), 36)
    keep = Plane.ellipse_segments((0, 0), (s1, 0), (0, s2), 36) + [((-R, 0), (R, 0)), ((0, -top), (0, top))]
    for at, n, colour in (((s1, 0), s1, "blue"), ((0, s2), s2, "orange")):
        spot = second.place(at, f"x{n}", keep, dist=9, inside=[shape])   # as wide as the sign and the number
        second.label(at, rf"\times {n}", colour, **spot)

    third = _unit_plane(scale=46, numbers=False, reach=1.75)
    _circle(third, 1, "gray", opacity=0.12, width=1.6)
    arc = []
    if not st["flip"] and abs(_heading(u1)) > 12:
        third.turn_arrow((0, 0), 1.25, 0, _heading(u1), "gray")
        arc = Plane.arc_segments((0, 0), 1.25, 0, _heading(u1))
    _pair_arrows(third, u1, u2, ("u_1", "u_2"), circle + arc)
    return row(first, second, third, captions=["1", "2", "3"], gap=44)


def patch_through(p):
    """The patch of checkpoint 3 on its way: before the warp, after the first turn and the stretch, and
    after the last step, which is B. The letter F shows a flip."""
    st = p["steps"]
    m = _steps(st)
    s1, s2 = st["sigma"]
    v1, v2, u1, u2 = (_unit(st[k]) for k in ("v1", "v2", "u1", "u2"))
    root = math.sqrt(m["nv"])
    SVt = [[x / root for x in r] for r in m["SVt"]]
    letter = [(2 * x - 1, 2 * y - 1) for x, y in F_SHAPE]

    first = _unit_plane(scale=46, numbers=False)
    _circle(first, 1, "gray", opacity=0.12, width=1.6)
    first.polygon(letter, "gray", opacity=0.22, width=1.2)
    _pair_arrows(first, v1, v2, ("v_1", "v_2"), Plane.ellipse_segments((0, 0), (1, 0), (0, 1)))

    panels = [first]
    for M, a, b, names in ((SVt, (s1, 0), (0, s2), (r"\sigma_1e_1", r"\sigma_2e_2")),
                           (m["B"], [s1 * t for t in u1], [s2 * t for t in u2], (r"\sigma_1u_1", r"\sigma_2u_2"))):
        f = _disc(s1, room=215, high=20, pad=18, grid=False, clear=40)
        f.grid(tick_step(f.s)).axes()
        f.ellipse((0, 0), a, b, "gray", opacity=0.12, width=1.6)
        f.polygon([_apply(M, q) for q in letter], "gray", opacity=0.22, width=1.2)
        _pair_arrows(f, a, b, names, Plane.ellipse_segments((0, 0), a, b), inside=[Plane.ellipse_points((0, 0), a, b, 36)])
        panels.append(f)
    return row(*panels, between="→", gap=34)


# ---- checkpoint 4: a camera that flattens

TURNS = range(-180, 180, 5)


def _camera_view(P):
    """The side from which the space of checkpoint 4 is drawn, as (turn, tilt): on the camera's side of
    the scene, so that the circle of unit steps at a right angle to v_3 turns the same way in the picture
    of space as the ellipse does in the image. It shows the three axes and the line of v_3 as four lines
    apart, v_3 neither end-on nor flat in the page, and is a textbook view (x towards the reader) where
    that side allows one. v_1 and v_2, at a right angle to v_3 in space, stay well off its line on the page,
    and off the arrows of the axes where they can."""
    c = _camera(P)
    look, side = _unit(c["look"]), _unit(c["cross"])  # the camera stands on the side of r_1 x r_2 (image: y up)
    across = [_unit(c["v1"]), _unit(c["v2"])]
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]

    def score(view):
        a, e = math.radians(view.turn), math.radians(view.tilt)
        eye = (-math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))  # from the scene to the reader
        opens = _dot(eye, side)   # 1 from the camera's own place, 0 from the edge of the circle
        pages = [view.page(v) for v in basis + [look]]
        seen = [math.hypot(*q) for q in pages]
        if opens < 0.3 or seen[3] < 0.45 or min(seen[:3]) < 0.4:
            return None
        heads = [math.atan2(q[1], q[0]) for q in pages]
        clear = math.pi  # between v_1 or v_2 and the arrow of an axis
        for q in map(view.page, across):
            head = math.atan2(q[1], q[0])
            off = abs(head - heads[3]) % math.pi
            if min(off, math.pi - off) < math.radians(20):
                return None
            clear = min([clear] + [abs(math.remainder(head - h, 2 * math.pi)) for h in heads[:3]])
        gaps = [abs(h - k) % math.pi for i, h in enumerate(heads) for k in heads[i + 1:]]
        gap = min(min(g, math.pi - g) for g in gaps)  # between two of the four lines
        return round(min(gap, 0.5) + min(seen[3], 0.8) + min(opens, 0.6) + (0.2 if -160 <= view.turn <= -65 else 0)
                     + min(clear, 0.2), 6)

    return Space.best_view([basis + [look]], turns=TURNS, score=score)


SPHERE = Plane.ellipse_segments((0, 0), (1, 0), (0, 1), 36)  # the outline of the unit sphere, on the page


def _space(P):
    turn, tilt = _camera_view(P)
    f = Space(x=(-1.3, 1.3), y=(-1.3, 1.3), z=(-1.3, 1.3), turn=turn, tilt=tilt, scale=74, pad=24)
    f.ellipse((0, 0), (1, 0), (0, 1), "gray", opacity=0.07, width=1.4)  # the outline of the unit sphere, on the page
    for a in ((1.3, 0, 0), (0, 1.3, 0), (0, 0, 1.3)):
        f.segment([-t for t in a], a, "light", width=1.1)
    return f


def _basis_arrows(f, names=True, colours=("blue", "orange", "teal"), avoid=()):
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    lines = [((0, 0, 0), v) for v in basis] + SPHERE + list(avoid)
    for v, colour, name in zip(basis, colours, ("e_1", "e_2", "e_3")):
        f.vector(v, colour, width=2.6 if names else 2.0)
        if names:
            f.label(v, name, colour, **f.place(v, name, lines, dist=10))


def camera_axes(p):
    """Space with its three basis vectors and the sphere of unit steps, and the image with the three
    arrows that the variant's P makes of them. Neither the ellipse nor the lost direction is drawn."""
    P = p["P"]
    space = _space(P)
    _basis_arrows(space)
    image = Plane(x=(-5, 5), y=(-5, 5), scale=24, pad=22)
    image.grid().axes()
    image.numbers()
    cols = _columns(P)
    arrows = [((0, 0), c) for c in cols]
    for c, colour, name in zip(cols, ("blue", "orange", "teal"), ("Pe_1", "Pe_2", "Pe_3")):
        image.vector(c, colour, width=2.6)
        image.label(c, name, colour, **image.place(c, name, arrows, dist=11))
    return row(space, image, between="→", gap=44)


def flattened(p):
    """The answer of checkpoint 4. In space: the lost direction v_3 as a whole line, the circle of unit
    steps at a right angle to it, and v_1 and v_2 on that circle. In the image: the ellipse that the unit
    sphere is drawn as, its half-axes, the three drawn axes inside it, and the point where v_3 lands."""
    P = p["P"]
    c = _camera(P)
    l1, l2 = c["l"]
    v1, v2, v3 = _unit(c["v1"]), _unit(c["v2"]), _unit(c["look"])
    u1, u2 = _unit(c["u1"]), _unit(c["u2"])
    space = _space(P)
    _basis_arrows(space, names=False, colours=(FAINT["blue"], FAINT["orange"], FAINT["teal"]))
    space.ellipse((0, 0, 0), v1, v2, "gray", opacity=0.16, width=1.4)
    reach = 1.22 / math.hypot(*space.project(v3))  # the line ends a little outside the outline of the sphere
    far = [reach * t for t in v3]
    space.segment([-t for t in far], far, "ink", width=2.2)
    basis = [((0, 0, 0), e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]  # the faint arrows
    lines = [((0, 0, 0), v1), ((0, 0, 0), v2), ([-t for t in far], far)] + basis + SPHERE + Space.ellipse_segments((0, 0, 0), v1, v2)
    disc = [Space.ellipse_points((0, 0, 0), v1, v2, 36)]
    space.arrow((0, 0, 0), v1, "green", width=2.6).arrow((0, 0, 0), v2, "purple", width=2.6)
    space.label(far, "v_3", "ink", **space.place(far, "v_3", lines))
    space.label(v1, "v_1", "green", **space.place(v1, "v_1", lines, inside=disc))
    space.label(v2, "v_2", "purple", **space.place(v2, "v_2", lines, inside=disc))

    image = _disc(math.sqrt(l1), room=280, high=24, clear=44)
    a1, a2 = [math.sqrt(l1) * t for t in u1], [math.sqrt(l2) * t for t in u2]
    image.ellipse((0, 0), a1, a2, "gray", opacity=0.14, width=1.6)
    for col, colour in zip(_columns(P), ("blue", "orange", "teal")):
        image.vector(col, FAINT[colour], width=2.0)
    _pair_arrows(image, a1, a2, (r"\sigma_1u_1", r"\sigma_2u_2"), Plane.ellipse_segments((0, 0), a1, a2),
                 inside=[Plane.ellipse_points((0, 0), a1, a2, 36)])
    image.point((0, 0), color="ink", r=4)
    return row(space, image, between="→", gap=44)


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    """What the pages show besides the givens. `w_` belongs to the warp A (checkpoints 1 and 2), `b_`
    to the three steps of B (checkpoint 3), `c_` to the camera P (checkpoint 4)."""
    A = p["A"]
    (a, b), (c, d) = A
    w = _warp(A)
    (l1, l2), (s1, s2), n = w["l"], w["s"], w["n"]
    det = a * d - b * c
    u1, u2 = _primitive(w["t1"]), _primitive(w["t2"])  # A v_i = sigma_i u_i, as whole vectors
    disc = (a + d) ** 2 - 4 * det
    if disc < 0:
        eig = None
    elif math.isqrt(disc) ** 2 == disc and (a + d + math.isqrt(disc)) % 2 == 0:
        eig = [str((a + d + math.isqrt(disc)) // 2), str((a + d - math.isqrt(disc)) // 2)]
    else:
        eig = [f"{(a + d + math.sqrt(disc)) / 2:.2f}", f"{(a + d - math.sqrt(disc)) / 2:.2f}"]
    out = {
        "w_G": w["G"], "w_l1": l1, "w_l2": l2, "w_s1": s1, "w_s2": s2,
        "w_col1": _root(w["G"][0][0]), "w_col2": _root(w["G"][1][1]),
        "w_poly": _poly(l1 + l2, det * det), "w_eig": eig, "w_eig_exact": bool(eig) and "." not in eig[0],
        "w_eig_poly": _poly(a + d, det), "w_n": n,
        "w_v1_tex": _over_root(n, _column(w["v1"])), "w_v2_tex": _over_root(n, _column(w["v2"])),
        "w_a1_tex": _over_root(n, _column(w["t1"])), "w_a2_tex": _over_root(n, _column(w["t2"])),
        "w_dot": " + ".join(f"({x})({y})" if y < 0 else f"({x}) \\cdot {y}" if x < 0 else f"{x} \\cdot {y}"
                            for x, y in zip(w["t1"], w["t2"])),
        "w_u1_tex": _over_root(_dot(u1, u1), _column(u1)), "w_u2_tex": _over_root(_dot(u2, u2), _column(u2)),
    }

    st = p["steps"]
    m = _steps(st)
    out.update({
        "b_s1": st["sigma"][0], "b_s2": st["sigma"][1], "b_flip": st["flip"],
        "b_v1_tex": _over_root(m["nv"], _column(st["v1"])), "b_v2_tex": _over_root(m["nv"], _column(st["v2"])),
        "b_u1_tex": _over_root(m["nu"], _column(st["u1"])), "b_u2_tex": _over_root(m["nu"], _column(st["u2"])),
        "b_v1_pair": _pair(st["v1"]), "b_v2_pair": _pair(st["v2"]), "b_u1_pair": _pair(st["u1"]), "b_u2_pair": _pair(st["u2"]),
        "b_root_v": _root(m["nv"]), "b_root_u": _root(m["nu"]),
        "b_U_tex": _over_root(m["nu"], _matrix(m["U"])), "b_Vt_tex": _over_root(m["nv"], _matrix(_transpose(m["V"]))),
        "b_S": m["S"], "b_B": m["B"], "b_Bt": _transpose(m["B"]),
    })

    P = p["P"]
    cam = _camera(P)
    cl1, cl2 = cam["l"]
    cols = _columns(P)
    sizes = [_dot(col, col) for col in cols]
    longest = [k for k in range(3) if sizes[k] == max(sizes)]
    out.update({
        "c_PPt": cam["PPt"], "c_l1": cl1, "c_poly": _poly(cl1 + cl2, cl1 * cl2),
        "c_s1": _root(cl1), "c_s2": _root(cl2),
        "c_u1": cam["u1"], "c_look": cam["look"], "c_cross": cam["cross"], "c_r1": P[0], "c_r2": P[1],
        "c_longest": [k + 1 for k in longest], "c_longest_cols": [cols[k] for k in longest], "c_longest_len": _root(max(sizes)),
        "c_Sigma": [[_root(cl1), 0, 0], [0, _root(cl2), 0]],
    })
    return out
