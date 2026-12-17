"""Figures of vectors-gate (D-020).

One triangle per attempt, drawn the same way on every page of a variant: its edges in ink over a
light gray fill, the vertices as ink points. One colour for one role: blue is the first arrow (B - A,
u, the side d), orange the second (C - A, v, w), green a result (the point P, the angle, the height),
purple something derived (the projection and its foot, the cross product c), teal the camera E, gray
guides (the axes, drawn beside a figure of space in the same view, and right angles), red a mistake.

A gate checks, so its briefs draw the givens only: the triangle in space, the arrows its definition
names, the angle or the line a question points at, the camera. Never P when P is asked, a foot, a
normal or a size. The after pages draw what the answer means: the walk to P, the angle and the height
on the triangle laid flat on the page (so that angles and right angles look true), the normal in
space. No widget: the briefs belong to a gate, and the after pages need none.

Space is seen from `Space.best_view` of the three edges and the normal, the same view on every page
of a variant. Small helpers here: `_flat` lays the plane of the triangle on the page.
"""
import math

from draw import Plane, Space, fit, row

TRI = "gray"            # the fill of the triangle
LATTICE = "#b9cdf6"     # the grid the two edges draw in the plane
FAINT = {"blue": "#a9c1f5", "orange": "#f6b896"}


# ---- arithmetic

def _sub(a, b):
    return [x - y for x, y in zip(a, b)]


def _add(a, b):
    return [x + y for x, y in zip(a, b)]


def _mul(k, a):
    return [k * x for x in a]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _unit(a):
    return _mul(1 / math.sqrt(_dot(a, a)), a)


def _frac(v):
    """A fraction stored as [numerator, denominator]."""
    return v[0] / v[1]


def _point_P(p):
    return [_frac(x) for x in p["P"]]


def _edges(p):
    A, B, C = p["A"], p["B"], p["C"]
    return _sub(B, A), _sub(C, A)


def _normal(p):
    e1, e2 = _edges(p)
    return _cross(e1, e2)


def _flat(origin, along, towards):
    """The plane through `origin` that holds the arrows `along` and `towards`, laid on the page:
    `along` points to the right, and `towards` goes up."""
    u1 = _unit(along)
    u2 = _unit(_sub(towards, _mul(_dot(towards, u1), u1)))
    return lambda q: (_dot(_sub(q, origin), u1), _dot(_sub(q, origin), u2))


# ---- space

TEXTBOOK = range(-160, -64, 5)                        # x towards you: the turns `best_view` tries first
EDGE_ON = (0.03, 0.25)                                # how open the plane may be seen, edge on (0 is a line)


def _seen(n, turn, tilt):
    """How square-on a plane with the normal n is seen: 1 face on, 0 edge on (as `best_view` measures
    its `faces`)."""
    a, e = math.radians(turn), math.radians(tilt)
    towards_you = (-math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))
    return abs(_dot(n, towards_you)) / math.sqrt(_dot(n, n))


def _view(p):
    """The view of the briefs: `Space.best_view` of the three edges with the triangle open (`faces`),
    the axes kept apart as whole lines; the textbook turns first, then any turn."""
    e1, e2 = _edges(p)
    n = _normal(p)
    for turns in (TEXTBOOK, range(-180, 180, 5)):
        view = Space.best_view([e1, e2, _sub(e2, e1)], turns=turns, faces=[n], axis_lines=True)
        if _seen(n, *view) >= 0.5:
            return view
    return view


def _edge_on_view(p, extra):
    """The view of the normal's after page: the plane of the triangle seen nearly edge on (EDGE_ON),
    so that its two sides show, chosen by `best_view` among those views (the normal and `extra` apart
    and off the axes); the first tilt, in order of preference, that has one."""
    n = _normal(p)
    for most in (0.15, EDGE_ON[1]):        # a thin band first
        for tilt in (24, 18, 30, 12, 36, 6, 42, 48):
            turns = [t for t in range(-180, 180, 5) if EDGE_ON[0] <= _seen(n, t, tilt) <= most]
            if turns:
                view = Space.best_view([n] + list(extra), turns=turns, tilts=(tilt,), axis_lines=True)
                if EDGE_ON[0] <= _seen(n, *view) <= most:
                    return view
    raise ValueError("no view sees the triangle edge on")


def _space(p, points, room=340, view=None):
    """Space around the points, seen from the variant's view: no floor and no axes, so that the
    triangle fills the figure (`_framed` adds the axes beside it). Returns it and an empty list of what
    labels keep clear of."""
    box = {k: (min(q[i] for q in points) - 0.4, max(q[i] for q in points) + 0.4) for i, k in enumerate("xyz")}
    turn, tilt = view or _view(p)
    probe = Space(**box, turn=turn, tilt=tilt, scale=1, pad=0, fit=points)
    f = Space(**box, turn=turn, tilt=tilt, scale=min(56.0, room / max(probe.width, probe.height)), pad=26,
              fit=points)
    return f, []


def _axes(view):
    """The directions of the axes, seen from `view`: drawn beside a figure of space."""
    axes = Space(x=(0, 1.2), y=(0, 1.2), z=(0, 1.2), turn=view[0], tilt=view[1], scale=40, pad=22)
    return axes.axes(color="#4b5563")


def _framed(p, f):
    """The figure, and beside it the directions of the axes in the same view."""
    return row(f, _axes(_view(p)), gap=12)


def _triangle(f, p, avoid):
    """The triangle; returns its vertices' labels, to place last."""
    A, B, C = p["A"], p["B"], p["C"]
    f.polygon([A, B, C], TRI, opacity=0.16, stroke=False)
    for a, b in ((A, B), (B, C), (C, A)):
        f.segment(a, b, "ink", width=1.8)
        avoid.append((tuple(a), tuple(b)))
    for q in (A, B, C):
        f.point(q, color="ink")
    return [(A, "A", "ink"), (B, "B", "ink"), (C, "C", "ink")]


def _names(f, items, avoid, dist=12, inside=()):
    """Labels [(at, text, colour)], each clear of `avoid`, of the shapes `inside` and of the labels
    before it."""
    for at, text, colour in items:
        f.label(at, text, colour, **f.place(at, text, avoid, dist=dist, inside=inside))


def _flat_frame(points, room=300, high=40, clear=26, tallest=380):
    """A bare plane (no grid: the plane of the triangle has no coordinates of its own) that holds the
    points, never taller than `tallest` pixels."""
    x, y, s = fit(points, room=room, high=high, low=10, clear=clear)
    s = min(s, tallest / (y[1] - y[0]))
    return Plane(x, y, scale=s, pad=14)


# ---- the overview: a mesh (fixed numbers, no variant)

def mesh(p):
    """A small surface made of triangles, one of them shaded (a wireframe: no triangle hides another)."""
    def z(i, j):
        return 0.9 * math.sin(0.9 * i + 0.3) + 0.6 * math.cos(1.1 * j)

    nx, ny = 5, 4
    pts = {(i, j): (i * 1.1, j * 1.1, z(i, j)) for i in range(nx + 1) for j in range(ny + 1)}
    f = Space(x=(0, nx * 1.1), y=(0, ny * 1.1), z=(-1.6, 1.6), turn=-125, tilt=28, scale=46, pad=16)
    for i in range(nx + 1):
        for j in range(ny + 1):
            for di, dj in ((1, 0), (0, 1), (1, 1)):
                if i + di <= nx and j + dj <= ny:
                    f.segment(pts[i, j], pts[i + di, j + dj], "#b6bcc6", width=1.1)
    shaded = (pts[3, 1], pts[3, 2], pts[2, 1])
    f.polygon(shaded, "#9ca3af", opacity=0.9, stroke=False)
    for a, b in zip(shaded, shaded[1:] + shaded[:1]):
        f.segment(a, b, "ink", width=2)
    for q, name in zip(shaded, "ABC"):
        f.point(q, color="ink")
    avoid = [(shaded[k], shaded[(k + 1) % 3]) for k in range(3)]
    _names(f, list(zip(shaded, "ABC", ["ink"] * 3)), avoid)
    return f


# ---- checkpoint 1: a linear combination

def combination_givens(p):
    """The triangle, the two edges that leave A as arrows, and P when it is given (reverse mode)."""
    A = p["A"]
    e1, e2 = _edges(p)
    points = [p["A"], p["B"], p["C"]] + ([_point_P(p)] if p["mode"] == "reverse" else [])
    f, avoid = _space(p, points)
    labels = _triangle(f, p, avoid)
    f.vector(e1, "blue", start=A, width=2.6)
    f.vector(e2, "orange", start=A, width=2.6)
    if p["mode"] == "reverse":
        P = _point_P(p)
        f.point(P, color="green", r=4.2)
        labels.append((P, "P", "green"))
    _names(f, labels, avoid, inside=[[p["A"], p["B"], p["C"]]])
    return _framed(p, f)


def combination_walk(p):
    """The plane of the triangle laid flat, with the grid of B - A and C - A: from A, s times along
    the first edge, then t times along the second, to P."""
    A, B, C = p["A"], p["B"], p["C"]
    e1, e2 = _edges(p)
    s, t = _frac(p["s"]), _frac(p["t"])
    flat = _flat(A, e1, e2)
    a, b, c = flat(A), flat(B), flat(C)
    u, v = b, c                                   # the two edges on the page (A is at the origin)

    def at(m, n):
        return (m * u[0] + n * v[0], m * u[1] + n * v[1])

    P = at(s, t)
    i = (min(0, math.floor(s)), max(1, math.ceil(s)))
    j = (min(0, math.floor(t)), max(1, math.ceil(t)))
    f = _flat_frame([at(m, n) for m in i for n in j] + [P], room=560, high=44)
    f.lattice(u, v, i, j, LATTICE)
    grid = ([(at(m, j[0]), at(m, j[1])) for m in range(i[0], i[1] + 1)]
            + [(at(i[0], n), at(i[1], n)) for n in range(j[0], j[1] + 1)])
    f.polygon([a, b, c], TRI, opacity=0.25, stroke=True, width=1.8)
    f.vector(u, FAINT["blue"], width=5).vector(v, FAINT["orange"], width=5)
    mid = at(s, 0)
    f.arrow(a, mid, "blue", width=2.2)
    f.arrow(mid, P, "orange", width=2.2)
    for q in (a, b, c):
        f.point(q, color="ink")
    f.point(P, color="green", r=4.5)
    avoid = [(a, b), (b, c), (c, a), (a, mid), (mid, P), ((0, 0), u), ((0, 0), v)] + grid
    shapes = [[a, b, c]]
    _names(f, [(a, "A", "ink"), (b, "B", "ink"), (c, "C", "ink"), (P, "P", "green")], avoid, inside=shapes)
    _names(f, [(at(s / 2, 0), "s(B − A)", "blue"), (at(s, t / 2), "t(C − A)", "orange")], avoid, dist=9,
           inside=shapes)
    return f


# ---- checkpoint 2: an angle

def _others(name):
    return [n for n in "ABC" if n != name]


def angle_givens(p):
    """The triangle in space, with an arc at the vertex whose angle is asked (no size)."""
    f, avoid = _space(p, [p["A"], p["B"], p["C"]])
    labels = _triangle(f, p, avoid)
    V = p[p["angle_at"]]
    X, Y = (p[n] for n in _others(p["angle_at"]))
    f.angle(V, X, Y, "green", radius=32, clamp=True)
    _names(f, labels, avoid, inside=[[p["A"], p["B"], p["C"]]])
    return _framed(p, f)


def _flat_triangle(p, base):
    """The triangle laid flat with the side `base` (two names) along the page, the third vertex above."""
    X, Y = (p[n] for n in base)
    V = p[next(n for n in "ABC" if n not in base)]
    flat = _flat(X, _sub(Y, X), _sub(V, X))
    return {n: flat(p[n]) for n in "ABC"}


def _bisector(V, X, Y):
    """The unit arrow along the bisector of the angle at V between the directions to X and Y."""
    ux, uy = (X[0] - V[0]) / math.dist(V, X), (X[1] - V[1]) / math.dist(V, X)
    vx, vy = (Y[0] - V[0]) / math.dist(V, Y), (Y[1] - V[1]) / math.dist(V, Y)
    norm = math.hypot(ux + vx, uy + vy)
    return (ux + vx) / norm, (uy + vy) / norm


def _angle_mark(f, V, X, Y, colour, label, avoid, inside, radius=30.0):
    """The arc of the angle at V (`angle`, clamped to the arms), and its label placed by `place` from a
    point on the bisector just outside the arc, clear of the arms, the arc and the triangle."""
    f.angle(V, X, Y, colour, radius=radius, clamp=True)
    r = max(8.0, min(radius, 0.6 * min(math.dist(V, X), math.dist(V, Y)) * f.s)) / f.s   # what `clamp` keeps
    bx, by = _bisector(V, X, Y)
    t1, t2 = math.atan2(X[1] - V[1], X[0] - V[0]), math.atan2(Y[1] - V[1], Y[0] - V[0])
    d = (t2 - t1 + math.pi) % (2 * math.pi) - math.pi
    arc = [(V[0] + r * math.cos(t1 + d * k / 8), V[1] + r * math.sin(t1 + d * k / 8)) for k in range(9)]
    spot = (V[0] + bx * (r + 6 / f.s), V[1] + by * (r + 6 / f.s))
    f.label(spot, label, colour, **f.place(spot, label, avoid + arc, dist=8, inside=inside))
    return arc


def angle_inside_outside(p):
    """Left: the two arrows that leave the vertex, and the angle between them. Right: into the vertex
    along one side and out along the other: the angle outside."""
    at = p["angle_at"]
    o1, o2 = _others(at)
    pts = _flat_triangle(p, [at, o1])
    V, X, Y = pts[at], pts[o1], pts[o2]
    beyond = (V[0] - 0.7 * (X[0] - V[0]), V[1] - 0.7 * (X[1] - V[1]))      # the line from X on past V
    shapes = [[V, X, Y]]
    panels = []
    for inside in (True, False):
        f = _flat_frame([V, X, Y, beyond], room=340, high=70, clear=30)
        f.polygon([V, X, Y], TRI, opacity=0.16, stroke=True, width=1.4)
        if inside:
            f.arrow(V, X, "blue", width=2.4)
            f.arrow(V, Y, "orange", width=2.4)
            avoid = [(V, X), (V, Y), (X, Y)]
            avoid += _angle_mark(f, V, X, Y, "green", "\\theta", avoid, shapes)
        else:
            f.arrow(X, V, "red", width=2.4)
            f.segment(V, beyond, "red", width=1.2, dashed=True)
            f.arrow(V, Y, "orange", width=2.4)
            avoid = [(V, X), (V, Y), (X, Y), (V, beyond)]
            avoid += _angle_mark(f, V, beyond, Y, "red", "180° − \\theta", avoid, shapes)
        for q in (V, X, Y):
            f.point(q, color="ink")
        _names(f, [(V, at, "ink"), (X, o1, "ink"), (Y, o2, "ink")], avoid, inside=shapes)
        panels.append(f)
    return row(*panels, gap=40)


# ---- checkpoint 3: a height

def height_givens(p):
    """The triangle in space, the vertex the height leaves from, and the line through the other two,
    dashed past the triangle by one side's length on both sides: every foot (X + kappa d, kappa from
    -2/3 to 9/5) is on the drawn line and away from its ends, which tell nothing."""
    X, Y = p[p["side"][0]], p[p["side"][1]]
    d = _sub(Y, X)
    ends = [_add(X, _mul(-1.0, d)), _add(Y, _mul(1.0, d))]
    f, avoid = _space(p, [p["A"], p["B"], p["C"]] + ends)
    f.segment(tuple(ends[0]), tuple(X), "blue", width=1.4, dashed=True)
    f.segment(tuple(Y), tuple(ends[1]), "blue", width=1.4, dashed=True)
    avoid += [(tuple(ends[0]), tuple(ends[1]))]
    labels = _triangle(f, p, avoid)
    f.segment(tuple(X), tuple(Y), "blue", width=2.4)
    V = p[p["height_from"]]
    f.point(V, color="orange", r=4.6)
    labels = [(q, n, "orange" if q is V else "ink") for q, n, _ in labels]
    _names(f, labels, avoid, inside=[[p["A"], p["B"], p["C"]]])
    return _framed(p, f)


def _height_parts(p):
    """X, Y, V and the foot F, on the page, with the side along it."""
    Xn, Yn = p["side"]
    pts = _flat_triangle(p, [Xn, Yn])
    X, Y, V = pts[Xn], pts[Yn], pts[p["height_from"]]
    F = (V[0], 0.0)
    return X, Y, V, F


def height_projection(p):
    """The triangle laid flat with the side along the page: d and w from X, the projection of w onto d
    leading to the foot F, and the rest of w, from F to V, which is the height."""
    Xn, Yn = p["side"]
    Vn = p["height_from"]
    X, Y, V, F = _height_parts(p)
    lo, hi = min(X[0], Y[0], F[0]), max(X[0], Y[0], F[0])
    pad = 0.15 * (hi - lo)
    f = _flat_frame([X, Y, V, F, (lo - pad, 0), (hi + pad, 0)], room=320, high=44)
    f.segment((lo - pad, 0), (hi + pad, 0), FAINT["blue"], width=1.4, dashed=True)
    f.polygon([X, Y, V], TRI, opacity=0.16, stroke=True, width=1.2)
    f.arrow(X, F, "purple", width=5)
    f.arrow(X, Y, "blue", width=2.2)
    f.arrow(X, V, "orange", width=2.2)
    f.segment(F, V, "green", width=2.6)
    f.right_angle(F, V, X if abs(F[0] - X[0]) > 1e-9 else Y, size=10)
    for q in (X, Y, V):
        f.point(q, color="ink")
    f.point(F, color="purple", r=4.2)
    avoid = [(X, Y), (X, V), (Y, V), (X, F), (F, V), ((lo - pad, 0), (hi + pad, 0))]
    shapes = [[X, Y, V]]
    _names(f, [(X, Xn, "ink"), (Y, Yn, "ink"), (V, Vn, "ink"), (F, "F", "purple")], avoid, inside=shapes)
    # d beside the middle of its arrow; w a third of the way along its arrow from X, away from the height
    _names(f, [(((X[0] + Y[0]) / 2, 0), "d", "blue"), ((X[0] + (V[0] - X[0]) / 3, V[1] / 3), "w", "orange")],
           avoid, dist=9)
    return f


# ---- checkpoint 4: a normal and an area

def normal_givens(p):
    """The triangle in space and the camera E."""
    E = p["E"]
    f, avoid = _space(p, [p["A"], p["B"], p["C"], E])
    labels = _triangle(f, p, avoid)
    f.point(E, color="teal", r=4.6)
    labels.append((E, "E", "teal"))
    _names(f, labels, avoid, inside=[[p["A"], p["B"], p["C"]]])
    return _framed(p, f)


def _parallelogram(p, room=270):
    """The triangle laid flat, half of the parallelogram on B - A and C - A."""
    pts = _flat_triangle(p, ["A", "B"])
    a, b, c = pts["A"], pts["B"], pts["C"]
    d = (b[0] + c[0] - a[0], b[1] + c[1] - a[1])
    f = _flat_frame([a, b, c, d], room=room, high=50)
    f.polygon([a, b, d, c], "purple", opacity=0.08, stroke=True, width=1.2, dashed=True)
    f.polygon([a, b, c], TRI, opacity=0.3, stroke=True, width=1.6)
    f.arrow(a, b, "blue", width=2.2).arrow(a, c, "orange", width=2.2)
    for q in (a, b, c):
        f.point(q, color="ink")
    _names(f, [(a, "A", "ink"), (b, "B", "ink"), (c, "C", "ink")], [(a, b), (a, c), (b, d), (c, d), (b, c)],
           inside=[[a, b, d, c]])
    return f


def normal_and_camera(p):
    """Left: the parallelogram on the two edges, laid flat; the triangle is half of it. Right: space
    seen nearly along the plane of the triangle, so that its two sides show: the cross product c
    (purple, dashed) points to the side away from the camera, n (green) to the camera's side, both
    drawn 2 units long; a teal arrow from A points towards the camera (2.5 units long: E may be far)."""
    A, B, C, E = p["A"], p["B"], p["C"], p["E"]
    c = _normal(p)
    G = [sum(q[k] for q in (A, B, C)) / 3 for k in range(3)]
    away = _add(G, _mul(2, _unit(c)))
    towards = _add(G, _mul(-2, _unit(c)))
    camera = _add(A, _mul(2.5, _unit(_sub(E, A))))
    view = _edge_on_view(p, [_sub(E, A)])
    assert _seen(c, *view) < 0.25, "the caption says the plane is seen almost edge on"
    # a patch of the plane around the triangle: seen almost edge on, a thin band with a side each way
    u1 = _unit(_sub(B, A))
    u2 = _unit(_cross(c, u1))
    reach = 1.4 * max(math.dist(G, q) for q in (A, B, C))
    patch = [_add(G, _add(_mul(i * reach, u1), _mul(j * reach, u2))) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    f, avoid = _space(p, [A, B, C, away, towards, camera] + patch, room=360, view=view)
    f.polygon(patch, "gray", opacity=0.1, stroke=True, width=0.8)
    labels = _triangle(f, p, avoid)
    f.arrow(A, camera, "teal", width=2.2)
    f.arrow(G, away, "purple", width=2.4, dashed=True)
    f.arrow(G, towards, "green", width=2.8)
    avoid += [(tuple(A), tuple(camera)), (tuple(G), tuple(away)), (tuple(G), tuple(towards))]
    labels += [(camera, "E", "teal"), (away, "c", "purple"), (towards, "n", "green")]
    _names(f, labels, avoid, inside=[[p["A"], p["B"], p["C"]]])
    return row(_parallelogram(p), f, _axes(view), gap=24)


def base_and_height(p):
    """The side of checkpoint 3 as the base, and the height onto it."""
    Xn, Yn = p["side"]
    X, Y, V, F = _height_parts(p)
    lo, hi = min(X[0], Y[0], F[0]), max(X[0], Y[0], F[0])
    f = _flat_frame([X, Y, V, F], room=260, high=48)
    if F[0] < min(X[0], Y[0]) - 1e-9 or F[0] > max(X[0], Y[0]) + 1e-9:
        f.segment((lo, 0), (hi, 0), FAINT["blue"], width=1.4, dashed=True)
    f.polygon([X, Y, V], TRI, opacity=0.3, stroke=True, width=1.6)
    f.segment(X, Y, "blue", width=3)
    f.segment(F, V, "green", width=2.6)
    f.right_angle(F, V, X if abs(F[0] - X[0]) > 1e-9 else Y, size=10)
    for q in (X, Y, V):
        f.point(q, color="ink")
    f.point(F, color="purple", r=3.6)
    _names(f, [(X, Xn, "ink"), (Y, Yn, "ink"), (V, p["height_from"], "ink"), (F, "F", "purple")],
           [(X, Y), (X, V), (Y, V), (F, V), ((lo, 0), (hi, 0))], inside=[[X, Y, V]])
    return f
