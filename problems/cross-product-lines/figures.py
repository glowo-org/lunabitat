"""Figures of cross-product-lines (D-020).

One colour for one role on every page: blue is the first factor of a cross product (a, the edge
Y - X, u = B - A, the pixel P or R), orange the second (b, the edge Z - X, v = C - A, the pixel Q);
green is what a cross product gives or says (a x b, the normal n, the line l through two pixels, the
pixel where two lines meet, the way the walk A, B, C turns); purple is an area or a given line (the
parallelogram and the triangle, the line m and the line n parallel to it); orange is also the second
given line k (the second factor of m x k); gray marks guides (axes, rays from the camera, the plane z = 1, the edges of a walk).
Screens are drawn with `y_down=True`. Briefs draw the givens only: the normal, the sense of the
walk, the line through two pixels and the meeting point are drawn on the after pages.

3D figures of a triangle pick their view with `Space.best_view` from any side (the triangle open, its
edges and normal off the axes; the camera figure looks along the triangle's plane instead), frame a
box that holds the triangle and the origin, and cut the frame to what is drawn; drops to the floor
z = 0 give the depth.
"""
import math

from draw import GRID, Plane, Space, fit, row, tick_step

FLAT = ((3, 1), (1, 2))      # the two flat arrows of checkpoint 2 (no variant has them as B - A, C - A)
JOIN = ((1, 2), (3, 3))      # the worked example of checkpoint 3 (variants.py keeps it out)


# ---- arithmetic

def _sub(a, b):
    return [x - y for x, y in zip(a, b)]


def _add(a, b):
    return [x + y for x, y in zip(a, b)]


def _scale(a, s):
    return [s * x for x in a]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _norm(a):
    return math.sqrt(sum(x * x for x in a))


def _unit(a, length=1.0):
    return _scale(a, length / _norm(a))


def _pair(v):
    return "(" + ", ".join(_num(t) for t in v) + ")"


def _num(t):
    t = float(t)
    return (str(int(t)) if t.is_integer() else f"{t:g}").replace("-", "−")


# ---- 3D helpers

TURNS = range(-180, 180, 5)  # any side: a triangle has no textbook view


def _view(vectors, faces=(), min_seen=0.6):
    """`Space.best_view` from any side, the axes counted as whole lines."""
    return Space.best_view(vectors, turns=TURNS, tilts=(10, 16, 22, 28, 34, 40), faces=faces, min_seen=min_seen,
                           axis_lines=True)


def _space(points, view, size=300, high=52.0, margin=0.6):
    """A Space around `points` and the origin, from `view` (turn, tilt), its frame cut to what is drawn:
    the points, the axes and the floor."""
    box = [(min(0, *(q[i] for q in points)) - margin, max(0, *(q[i] for q in points)) + margin) for i in range(3)]
    (x0, x1), (y0, y1), (z0, z1) = box
    drawn = [*points, (0, 0, z0), (0, 0, z1)] + [(x, y, 0) for x in (x0, x1) for y in (y0, y1)]
    kw = dict(x=box[0], y=box[1], z=box[2], turn=view[0], tilt=view[1], fit=drawn)
    probe = Space(**kw, scale=1, pad=0)
    return Space(**kw, scale=min(high, size / max(probe.width, probe.height)), pad=28)


def _stand(f, points):
    """The floor z = 0 as a light grid, and a dashed drop from each point to it: depth cues. Returns
    the drops, for `place(avoid=...)`."""
    f.floor()
    drops = []
    for q in points:
        if abs(q[2]) > 1e-9:
            f.drop(q, axes=False)
            drops.append(((q[0], q[1], 0), tuple(q)))
    return drops


def _inside(q, tri):
    """Whether the page point q lies inside the page triangle tri."""
    (ax, ay), (bx, by), (cx, cy) = tri
    d = [(bx - ax) * (q[1] - ay) - (by - ay) * (q[0] - ax), (cx - bx) * (q[1] - by) - (cy - by) * (q[0] - bx),
         (ax - cx) * (q[1] - cy) - (ay - cy) * (q[0] - cx)]
    return min(d) > 0 or max(d) < 0


def _crosses(a, b, c, d):
    """Whether the page segments ab and cd cross."""
    def side(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return side(a, b, c) * side(a, b, d) < 0 and side(c, d, a) * side(c, d, b) < 0


def _triangle_view(p):
    """One view for the triangle on the brief and on the after page: open, its three edges and its
    normal apart from each other and from the axes (`Space.best_view`), and, among the best view of
    each eighth of the turns, the one whose triangle hides the least of the axes."""
    X, Y, Z = _order(p)
    arrows, faces = [_sub(Y, X), _sub(Z, X), _sub(Z, Y), p["cross"]], [p["cross"]]
    views = [_view(arrows, faces)]
    for k in range(8):
        views.append(Space.best_view(arrows, turns=range(-180 + 45 * k, -135 + 45 * k, 5), tilts=(10, 16, 22, 28, 34, 40),
                                     faces=faces, axis_lines=True))
    pts = (p["A"], p["B"], p["C"])
    box = [(min(0, *(q[i] for q in pts)) - 0.6, max(0, *(q[i] for q in pts)) + 0.6) for i in range(3)]
    axes = [[tuple(box[i][end] if k == i else 0 for k in range(3)) for end in (0, 1)] for i in range(3)]

    def covered(view):
        """How much of the axes the triangle hides: the origin and the axes' names inside it, and the
        crossings of the axes with its edges."""
        probe = Space(turn=view[0], tilt=view[1], scale=1, pad=0)
        tri = [probe.project(q) for q in pts]
        names = [probe.project(tuple(c * 1.15 for c in a[1])) for a in axes]
        hits = sum(_inside(q, tri) for q in [probe.project((0, 0, 0))] + names)
        for a, b in axes:
            for k in range(3):
                hits += 0.5 * _crosses(probe.project(a), probe.project(b), tri[k], tri[(k + 1) % 3])
        ends = [probe.project(a[1]) for a in axes]
        for i in range(3):
            for j in range(i + 1, 3):  # two axes on one line of the page (best_view allows it, axis_lines aside)
                d = abs(math.atan2(ends[i][1], ends[i][0]) - math.atan2(ends[j][1], ends[j][0])) % math.pi
                hits += 10 * (min(d, math.pi - d) < math.radians(25))
        return hits

    return min(views, key=covered)  # min keeps the first of equals: the overall best when it is clear


def _vertices(f, named, avoid):
    """The points of a triangle, each with its name placed clear of the edges and arrows."""
    for name, q in named.items():
        f.point(q, color="ink", r=3.4)
    for name, q in named.items():
        f.label(q, name, "ink", **f.place(q, name, avoid, dist=11, axes=True))


def _triangle(p):
    return {"A": p["A"], "B": p["B"], "C": p["C"]}


def _order(p):
    X, Y, Z = (p[name] for name in p["order"])
    return X, Y, Z


# ---- the overview

def three_jobs(p, lang="en"):
    """One product, three jobs: the normal of a triangle, the side of a pixel, the point on two lines."""
    words = {"en": ("which way it faces", "which side of an edge a pixel is on", "where two lines meet"),
             "vi": ("tam giác quay mặt về đâu", "điểm ảnh nằm bên nào của một cạnh", "hai đường thẳng cắt nhau ở đâu")}[lang]
    A, B, C = (0, 0, 0), (2.4, 0, 0.2), (0.4, 2.2, 0)
    n = _unit(_cross(_sub(B, A), _sub(C, A)), 1.6)
    centre = [sum(q[i] for q in (A, B, C)) / 3 for i in range(3)]
    s = Space(x=(-0.3, 2.7), y=(-0.3, 2.5), z=(-0.2, 1.9), turn=-60, tilt=24, scale=48, pad=16)
    s.polygon([A, B, C], "purple", opacity=0.16)
    s.vector(n, "green", start=centre, width=2.6)

    q = Plane(x=(0, 6), y=(0, 5), y_down=True, scale=30, pad=14)
    a, b, c = (1, 4), (5, 2), (3.4, 4.4)
    q.line(a, b, "light", width=1.2)
    q.arrow(a, b, "blue", width=2.4)
    for at in (a, b, c):
        q.point(at, color="ink")

    w = Plane(x=(0, 6), y=(0, 5), scale=30, pad=14)
    w.line((0, 1), (6, 4), "purple", width=2)
    w.line((0, 4.2), (6, 0.6), "orange", width=2)
    w.point(_meet2((0, 1), (6, 4), (0, 4.2), (6, 0.6)), color="green", r=4.5)
    return row(s, q, w, captions=list(words), gap=34)


def _meet2(a, b, c, d):
    """Where the line through a and b meets the line through c and d (a plain 2D helper)."""
    l1 = _cross([*a, 1], [*b, 1])
    l2 = _cross([*c, 1], [*d, 1])
    x = _cross(l1, l2)
    return (x[0] / x[2], x[1] / x[2])


# ---- checkpoint 1: a triangle in space

def cross_example(p, lang="en"):
    """The worked example's two edges, the parallelogram they span, a x b standing on it, and b x a."""
    a, b = (1, 2, 0), (0, 2, 1)
    c = _cross(a, b)  # (2, -1, 2), length 3
    f = _space([a, b, _add(a, b), c, _scale(c, -1)], _view([a, b, c], faces=[c]), size=320, high=56, margin=0.4)
    f.axes()
    f.polygon([(0, 0, 0), a, _add(a, b), b], "purple", opacity=0.18)
    f.vector(a, "blue", width=2.6).vector(b, "orange", width=2.6)
    f.vector(c, "green", width=2.8)
    f.vector(_scale(c, -1), "gray", width=1.6, dashed=True)
    o = (0, 0, 0)
    lines = [(o, a), (o, b), (o, c), (o, _scale(c, -1)), (a, _add(a, b)), (b, _add(a, b))]
    for v, colour, name in ((a, "blue", "a"), (b, "orange", "b"), (c, "green", "a \\times b"),
                            (_scale(c, -1), "gray", "b \\times a")):
        f.label(v, name, colour, **f.place(v, name, lines, dist=11, axes=True))
    return f


def your_triangle(p, lang="en"):
    """The variant's triangle, and the two edges that leave the first vertex of its order."""
    X, Y, Z = _order(p)
    f = _space([p["A"], p["B"], p["C"]], _triangle_view(p))
    drops = _stand(f, [p["A"], p["B"], p["C"]])
    f.axes()
    f.polygon([p["A"], p["B"], p["C"]], "purple", opacity=0.14, stroke=False)
    f.segment(Y, Z, "gray", width=1.4)
    f.arrow(X, Y, "blue", width=2.6)
    f.arrow(X, Z, "orange", width=2.6)
    o = p["order"]
    edges = [(X, Y), (X, Z), (Y, Z)] + drops
    _vertices(f, _triangle(p), edges)
    for (a, b), colour, name in (((X, Y), "blue", f"{o[1]} - {o[0]}"), ((X, Z), "orange", f"{o[2]} - {o[0]}")):
        mid = [(s + t) / 2 for s, t in zip(a, b)]
        f.label(mid, name, colour, **f.place(mid, name, edges, dist=12, axes=True))
    return f


def normal_and_area(p, lang="en"):
    """After: the parallelogram of the two edges, the triangle as half of it, and the normal n, drawn
    longer than 1 (half the shortest edge, 1.5 at least) so that it reads."""
    X, Y, Z = _order(p)
    e1, e2 = _sub(Y, X), _sub(Z, X)
    far = _add(Y, e2)
    centre = [sum(q[i] for q in (X, Y, Z)) / 3 for i in range(3)]
    shortest = min(_norm(e1), _norm(e2), _norm(_sub(Z, Y)))
    tip = _add(centre, _unit(p["cross"], max(1.5, 0.5 * shortest)))
    f = _space([p["A"], p["B"], p["C"], far, tip], _triangle_view(p))
    drops = _stand(f, [p["A"], p["B"], p["C"]])
    f.axes()
    f.polygon([X, Y, far, Z], "purple", opacity=0.07, dashed=True, width=1.3)
    f.polygon([X, Y, Z], "purple", opacity=0.22, stroke=False)
    f.arrow(X, Y, "blue", width=2.4)
    f.arrow(X, Z, "orange", width=2.4)
    f.point(centre, color="green", r=2.6)
    f.arrow(centre, tip, "green", width=2.8)
    lines = [(X, Y), (X, Z), (Y, far), (Z, far), (centre, tip)] + drops
    _vertices(f, _triangle(p), lines)
    f.label(tip, "n", "green", **f.place(tip, "n", lines, dist=10, axes=True))
    return f


def camera(p, lang="en"):
    """After: a camera at the origin, the normal n at A, and the arrow from A to the camera. Seen along
    the plane of the triangle (n and O - A both at nearly full length), so that the plane is a thin
    sliver and the side of it each arrow points to shows, also when O lies almost in that plane."""
    A = p["A"]
    n = _unit(p["cross"], 1.6)
    tip = _add(A, n)
    f = _space([p["A"], p["B"], p["C"], tip], _view([n, _scale(A, -1)], min_seen=0.85))
    drops = _stand(f, [p["A"], p["B"], p["C"]])
    f.axes()
    f.polygon([p["A"], p["B"], p["C"]], "purple", opacity=0.2)
    f.arrow(A, (0, 0, 0), "gray", width=1.9, dashed=True)
    f.arrow(A, tip, "green", width=2.8)
    f.point((0, 0, 0), color="ink", r=4.5)
    lines = [(p["A"], p["B"]), (p["B"], p["C"]), (p["C"], p["A"]), (A, (0, 0, 0)), (A, tip)] + drops
    f.label((0, 0, 0), "O", "ink", **f.place((0, 0, 0), "O", lines, dist=12, axes=True))
    _vertices(f, {"A": A}, lines)
    f.label(tip, "n", "green", **f.place(tip, "n", lines, dist=10, axes=True))
    return f


# ---- checkpoint 2: three pixels

def flat_cross(p, lang="en"):
    """Two arrows lying flat in the plane z = 0; their cross product stands straight up, as tall as
    their parallelogram is large."""
    (ux, uy), (vx, vy) = FLAT
    u, v = (ux, uy, 0), (vx, vy, 0)
    d = ux * vy - uy * vx  # 5
    f = Space(x=(-0.5, 4.5), y=(-0.5, 3.5), z=(0, d + 0.3), turn=-35, tilt=34, scale=40, pad=22)
    f.floor()
    f.axes()
    f.polygon([(0, 0, 0), u, _add(u, v), v], "purple", opacity=0.2)
    f.vector(u, "blue", width=2.6).vector(v, "orange", width=2.6)
    f.vector((0, 0, d), "green", width=2.8)
    o = (0, 0, 0)
    lines = [(o, u), (o, v), (o, (0, 0, d)), (u, _add(u, v)), (v, _add(u, v))]
    for at, colour, name in ((u, "blue", "u"), (v, "orange", "v"), ((0, 0, d), "green", "u \\times v")):
        f.label(at, name, colour, **f.place(at, name, lines, dist=11, axes=True))
    return f


def paper_left(p, lang="en"):
    """On squared paper, y up: v points to the left of u, the turn from u to v is counter-clockwise,
    and d > 0."""
    (ux, uy), (vx, vy) = FLAT
    f = Plane(x=(-1, 5), y=(-1, 4), scale=36, pad=20)
    f.grid().axes()
    f.numbers()
    far = (ux + vx, uy + vy)
    f.polygon([(0, 0), (ux, uy), far, (vx, vy)], "purple", opacity=0.16)
    f.vector((ux, uy), "blue", width=2.6).vector((vx, vy), "orange", width=2.6)
    a0, a1 = math.degrees(math.atan2(uy, ux)), math.degrees(math.atan2(vy, vx))
    f.turn_arrow((0, 0), 1.3, a0 + 3, a1 - 4, "gray")
    lines = [((0, 0), (ux, uy)), ((0, 0), (vx, vy)), ((ux, uy), far), ((vx, vy), far)]
    lines += f.arc_segments((0, 0), 1.3, a0, a1)
    f.label((ux, uy), "u", "blue", **f.place((ux, uy), "u", lines))
    f.label((vx, vy), "v", "orange", **f.place((vx, vy), "v", lines))
    return f


def _pixel_grid(f, x, y):
    """The borders of the pixels x[0]..x[1] by y[0]..y[1]: a pixel is the cell around its coordinates."""
    for k in range(x[0], x[1] + 2):
        f.segment((k - 0.5, y[0] - 0.5), (k - 0.5, y[1] + 0.5), GRID, width=1)
    for k in range(y[0], y[1] + 2):
        f.segment((x[0] - 0.5, k - 0.5), (x[1] + 0.5, k - 0.5), GRID, width=1)


def _cell(f, q, colour="ink", opacity=0.18):
    x, y = q
    f.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], colour,
              opacity=opacity, stroke=False)


def _pixels(f, p, arrows=True):
    a, b, c = p["pix_a"], p["pix_b"], p["pix_c"]
    f.polygon([a, b, c], "purple", opacity=0.12, stroke=False)
    for q in (a, b, c):
        _cell(f, q)
    lines = [(a, b), (a, c), (b, c)]
    if arrows:
        width = 2.4 if p["d"] > 6 else 1.6  # a thin triangle: the two arrows nearly overlap
        f.segment(b, c, "gray", width=1.2)
        f.arrow(a, b, "blue", width=width)
        f.arrow(a, c, "orange", width=width)
    for q in (a, b, c):
        f.point(q, color="ink", r=3)
    for name, q in (("A", a), ("B", b), ("C", c)):
        f.label(q, name, "ink", **f.place(q, name, lines, dist=12))
    return lines


def your_pixels(p, lang="en"):
    """The three pixels of the variant on a screen (y down), with B - A and C - A."""
    f = Plane(x=(-1, 10), y=(-1, 10), y_down=True, scale=26, pad=22)
    _pixel_grid(f, (0, 9), (0, 9))
    f.axes()
    f.numbers()
    _pixels(f, p)
    return f


def paper_and_screen(p, lang="en"):
    """After: the same three pixels drawn on paper (y up) and on a screen (y down); the walk A, B, C
    goes round the other way."""
    words = {"en": ("on paper, $y$ up: counter-clockwise", "on the screen, $y$ down: clockwise"),
             "vi": ("trên giấy, $y$ hướng lên: ngược chiều kim đồng hồ",
                    "trên màn hình, $y$ hướng xuống: theo chiều kim đồng hồ")}[lang]
    a, b, c = p["pix_a"], p["pix_b"], p["pix_c"]
    panels = []
    for down in (False, True):
        f = Plane(x=(-1, 10), y=(-1, 10), y_down=down, scale=22, pad=20)
        f.grid().axes()
        f.numbers(3)
        f.polygon([a, b, c], "purple", opacity=0.14, stroke=False)
        f.arrow(a, b, "gray", width=1.6)
        f.arrow(b, c, "gray", width=1.6)
        f.arrow(c, a, "gray", width=1.6)
        # the sense of the walk A, B, C round its middle: d > 0 in every variant, so the angle grows
        # from x towards y, which looks counter-clockwise on paper and clockwise on a screen
        g = ((a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3)
        start = math.degrees(math.atan2(a[1] - g[1], a[0] - g[0]))
        f.turn_arrow(g, 1.1, start + 20, start + 300, "green", width=2)
        for q in (a, b, c):
            f.point(q, color="ink", r=3)
        lines = [(a, b), (b, c), (c, a)] + f.arc_segments(g, 1.1, start, start + 300)
        for name, q in (("A", a), ("B", b), ("C", c)):
            f.label(q, name, "ink", **f.place(q, name, lines, dist=10))
        panels.append(f)
    return row(*panels, captions=list(words), gap=40)


# ---- checkpoint 3: lines in a picture

def _sheet(f, x=(-1.2, 3.8), y=(-0.8, 3.8)):
    """The plane z = 1 as a gray sheet."""
    f.polygon([(x[0], y[0], 1), (x[1], y[0], 1), (x[1], y[1], 1), (x[0], y[1], 1)], "gray", opacity=0.08, width=1)


def ray(p, lang="en"):
    """A pixel (x, y) put in space at (x, y, 1), on the plane z = 1; every multiple of that vector lies
    on the ray from the origin through it, (4, 2, 2) for one. Seen nearly from the side, so that heights read."""
    q = (2, 1, 1)
    f = Space(x=(-0.6, 4.6), y=(-0.6, 2.6), z=(0, 2.5), turn=-40, tilt=14, scale=58, pad=22)
    f.axes()
    _sheet(f, (-0.6, 4.4), (-0.6, 2.4))
    f.segment((0, 0, 0), (4.5, 2.25, 2.25), "gray", width=1.3, dashed=True)
    f.point((0, 0, 0), color="ink", r=3.4)
    f.point((4, 2, 2), color="blue", r=3.6, hollow=True)
    f.point(q, color="blue", r=4.4)
    lines = [((0, 0, 0), (4.5, 2.25, 2.25)), ((4.4, -0.6, 1), (4.4, 2.4, 1)), ((-0.6, -0.6, 1), (4.4, -0.6, 1)),
             ((-0.6, 2.4, 1), (4.4, 2.4, 1)), ((-0.6, -0.6, 1), (-0.6, 2.4, 1))]
    for at, text in ((q, "(2, 1, 1)"), ((4, 2, 2), "(4, 2, 2)")):
        f.label(at, text, "blue", **f.place(at, text, lines, dist=12, axes=True))
    f.note((4.4, -0.6, 1), "z = 1", offset=(-4, 14), anchor="end")
    return f


def join_in_space(p, lang="en"):
    """The worked example: the pixels P and Q on the plane z = 1, the plane through the origin that holds
    both rays, and l = p x q, perpendicular to it. Where that plane cuts z = 1 is the line through P and Q."""
    P, Q = (*JOIN[0], 1), (*JOIN[1], 1)
    l = _cross(P, Q)  # (-1, 2, -3)
    li = _unit(l, 1.5)
    # the image line -x + 2y - 3 = 0 on the sheet, from x = -1 to x = 4
    a, b = (-1, 1, 1), (4, 3.5, 1)
    box = dict(x=(-1.2, 4.2), y=(-0.6, 4), z=(-1.3, 1.2), turn=-66, tilt=26)  # by eye: fan, sheet and l open
    drawn = [(x, y, 1) for x in (-1.2, 4.2) for y in (-0.6, 4)] + [(0, 0, -1.3), (-1.2, 0, 0), (0, -0.6, 0), (4.6, 0, 0), (0, 4.4, 0), (0, 0, 1.5), li]
    probe = Space(**box, scale=1, pad=0, fit=drawn)
    f = Space(**box, scale=min(60.0, 340 / max(probe.width, probe.height)), pad=24, fit=drawn)
    f.axes()
    _sheet(f, (-1.2, 4.2), (-0.6, 4))
    o = (0, 0, 0)
    f.polygon([o, a, b], "purple", opacity=0.16, stroke=False)
    f.segment(a, b, "green", width=2.2)
    for q in (P, Q):
        f.segment(o, q, "gray", width=1.2, dashed=True)
    f.vector(li, "green", width=2.6)
    f.point(P, color="blue", r=4).point(Q, color="orange", r=4).point(o, color="ink", r=3)
    lines = [(a, b), (o, P), (o, Q), (o, li), (o, a), (o, b)]
    for at, colour, name in ((P, "blue", "p"), (Q, "orange", "q"), (li, "green", "l")):
        f.label(at, name, colour, **f.place(at, name, lines, dist=11, axes=True))
    return f


def _foot(line, at):
    """The point of the line nearest to `at`."""
    a, b, c = (float(t) for t in line)
    s = (a * at[0] + b * at[1] + c) / (a * a + b * b)
    return (at[0] - s * a, at[1] - s * b)


def _frame(points, room=330, high=30, low=9):
    x, y, s = fit(points, room=room, high=high, low=low, margin=1)
    return Plane(x, y, y_down=True, scale=s, pad=24), s


def _draw_line(f, line, colour, name, avoid, dashed=False, width=2):
    """The line (a, b, c) as far as the plane goes; returns where its name goes, near one end, and adds
    the drawn piece to `avoid`."""
    f.line_abc(line, colour, width=width, dashed=dashed)
    seg = f.visible_abc(line)
    if seg:
        at = tuple(seg[0][i] + 0.14 * (seg[1][i] - seg[0][i]) for i in range(2))
        avoid.append(seg)
        return at, name, colour
    return None


def _picture(f):
    """The picture, pixels 0..9 on both axes, as a gray frame."""
    f.polygon([(-0.5, -0.5), (9.5, -0.5), (9.5, 9.5), (-0.5, 9.5)], "gray", opacity=0.05, width=1)


def _lines_plane(p, extra=()):
    """The screen around the picture, the line n's nearest piece, and `extra` points."""
    centre = (4.5, 4.5)
    pts = [(-0.5, -0.5), (9.5, 9.5), _foot(p["line_n"], centre), *extra]
    return _frame(pts)


def _givens(f, p, labels):
    """The given lines and pixels of checkpoint 3; returns what a label keeps clear of."""
    avoid = []
    tags = [_draw_line(f, p["line_m"], "purple", "m", avoid),
            _draw_line(f, p["line_n"], "purple", "n", avoid, dashed=True)]
    if p["mode"] == "meet_first":
        tags.append(_draw_line(f, p["line_k"], "orange", "k", avoid))
        pixels = [(p["R"], "R", "blue")]
    else:
        pixels = [(p["P"], "P", "blue"), (p["Q"], "Q", "orange")]
    for q, _, colour in pixels:
        f.point(q, color=colour, r=4)
    for q, name, colour in pixels:
        labels.append((q, name, colour))
    labels += [t for t in tags if t]
    return avoid


def _write(f, labels, avoid):
    for at, name, colour in labels:
        f.label(at, name, colour, **f.place(at, name, avoid, dist=12))


def your_lines(p, lang="en"):
    """The given lines and pixels of checkpoint 3 on the screen, around the picture. In meet mode the
    crossing of m and k is a field: no grid and no numbers there, only the picture's corner pixels,
    so that it cannot be read off."""
    f, s = _lines_plane(p)
    if p["mode"] == "meet_first":
        f.axes()
        f.point((0, 0), color="gray", r=2.4).point((9, 9), color="gray", r=2.4)
        corners = [((0, 0), "(0, 0)"), ((9, 9), "(9, 9)")]
    else:
        f.grid(tick_step(s)).axes()
        f.numbers(tick_step(s))
        corners = []
    _picture(f)
    labels = []
    avoid = _givens(f, p, labels)
    for at, text in corners:
        f.note(at, text, offset=(-6, -12) if at == (0, 0) else (6, 12), anchor="end" if at == (0, 0) else "start")
    _write(f, labels, avoid)
    return f


def your_answer(p, lang="en"):
    """After: the line l and the pixel where two lines meet, with the givens."""
    meet = (p["meet_raw"][0] / p["meet_raw"][2], p["meet_raw"][1] / p["meet_raw"][2])
    f, s = _lines_plane(p, [meet])
    f.grid(tick_step(s)).axes()
    f.numbers(tick_step(s))
    _picture(f)
    labels = []
    avoid = _givens(f, p, labels)
    tag = _draw_line(f, p["line_raw"], "green", "l", avoid, width=2.4)
    if tag:
        labels.append(tag)
    f.point(meet, color="green", r=5)
    name = "X" if p["mode"] == "meet_first" else ""
    if name:
        labels.append((meet, name, "green"))
    avoid.append(meet)
    _write(f, labels, avoid)
    return f


def parallel(p, lang="en"):
    """After: m and n run side by side, both along the direction that m x n points to."""
    m, n = p["line_m"], p["line_n"]
    a, b = _foot(m, (4.5, 4.5)), _foot(n, (4.5, 4.5))
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    d = p["direction"]
    du = _unit(d, 2.4)
    span = math.hypot(a[0] - b[0], a[1] - b[1])
    reach = max(3.5, span / 2 + 2.5)
    x, y, s = fit([(mid[0] - reach, mid[1] - reach), (mid[0] + reach, mid[1] + reach)], room=280, high=30, low=8,
                  margin=0)
    f = Plane(x, y, y_down=True, scale=s, pad=22)
    f.grid(tick_step(s)).axes()
    f.numbers(tick_step(s))
    avoid = []
    labels = [_draw_line(f, m, "purple", "m", avoid), _draw_line(f, n, "purple", "n", avoid, dashed=True)]
    for q in (a, b):
        f.arrow(q, (q[0] + du[0], q[1] + du[1]), "green", width=2.6)
        avoid.append((q, (q[0] + du[0], q[1] + du[1])))
    tip = (a[0] + du[0], a[1] + du[1])
    avoid += [(0, 0), ((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1))]
    text = _pair(d)
    labels.append((tip, text, "green"))
    _write(f, [t for t in labels if t], avoid)
    return f


def rails(p, lang="en"):
    """A straight track seen along its length: two clicked pixels on each rail, the two lines through
    them, and the vanishing point where they meet."""
    f = Plane(x=(0, 16), y=(0, 10), y_down=True, scale=22, pad=14)
    f.polygon([(0, 0), (16, 0), (16, 10), (0, 10)], "gray", opacity=0.04, width=1)
    v = (8.6, 2.4)
    f.segment((0, v[1]), (16, v[1]), "light", width=1.2)
    left, right = (1.5, 10), (14.2, 10)
    for foot in (left, right):
        f.segment(foot, (foot[0] + 0.9 * (v[0] - foot[0]), foot[1] + 0.9 * (v[1] - foot[1])), "light", width=3.2)
    for k in range(7):  # sleepers, closer together further away
        t = 1 - 0.62 ** (k * 0.7 + 0.2)
        at = lambda foot: (foot[0] + t * (v[0] - foot[0]), foot[1] + t * (v[1] - foot[1]))
        f.segment(at(left), at(right), "light", width=2)
    for foot in (left, right):  # the line through the two clicked pixels, from the first one on
        f.segment((foot[0] + 0.15 * (v[0] - foot[0]), foot[1] + 0.15 * (v[1] - foot[1])), v, "green", width=1.6,
                  dashed=True)
    pts = []
    for foot, colour, names in ((left, "blue", ("p_1", "p_2")), (right, "orange", ("p_3", "p_4"))):
        for t, name in zip((0.15, 0.55), names):
            q = (foot[0] + t * (v[0] - foot[0]), foot[1] + t * (v[1] - foot[1]))
            f.point(q, color=colour, r=4)
            pts.append((q, name, colour))
    f.point(v, color="green", r=5)
    lines = [(left, v), (right, v)]
    for q, name, colour in pts:
        f.label(q, name, colour, **f.place(q, name, lines, dist=12))
    f.label(v, "v", "green", offset=(0, -14))
    return f


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    """Whether the camera of checkpoint 1's after page is almost in the triangle's plane (O - A less
    than about 6 degrees from it), where the figure cannot show the side clearly."""
    c, A = p["cross"], p["A"]
    cos = p["facing"] / (_norm(c) * _norm(A))
    return {"near_plane": abs(cos) < 0.1}
