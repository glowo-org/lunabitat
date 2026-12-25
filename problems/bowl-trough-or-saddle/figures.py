"""Figures of bowl-trough-or-saddle (D-020), and the numbers its pages show (`show`).

Three kinds of picture.

The plane of shifts: u to the right and v down, as in the image, so that a shift drawn there points
the way the window moves on the screen. Gradients live in the same plane.

A surface over that plane (the overview, and the after page of checkpoint 1): the height over a
shift is the form's value there. The plane lies on the floor as it does in the flat
pictures seen from above: u to the right, v towards the reader (`_sp`), so a bowl that is long
from the upper left to the lower right in a flat picture is long the same way here.

Pixels: a window as a row of shaded pixels with their gradients (as in two-stretches-at-right-angles),
and a patch of a detector's response as grey squares. They are in ink: grey is the data there.

One colour for one role on every page: blue is q_1, the direction of the larger eigenvalue, and
what belongs to it (the steep way, the short half-axis); orange is q_2, the direction of the smaller
eigenvalue (the flat way, the long half-axis); ink is a measurement (an error at a shift, a gradient
on its pixel); green is a result (the predicted error, the ellipse and its far end); gray is the
surface, a guide, and the gradients where they are only the background.

Briefs draw the givens only: no eigen-direction before checkpoint 2 is passed, and no level curve
of the learner's form before checkpoint 3 is passed. The surface of the after page of checkpoint 1
is drawn in space, without a scale to measure a half-axis on.

The fixed examples (BOWL, TROUGH, SADDLE of the overview) are no variant's: they are diagonal.
"""
import math
from fractions import Fraction

from draw import Plane, Space, View, canvas, fit, grey, row, tick_step

BOWL, TROUGH, SADDLE = (1, 0, 1), (1, 0, 0), (1, 0, -1)      # (a, b, c) of the overview's three surfaces
VIEW = (-115, 45)                                            # (turn, tilt): the side they are seen from
TURNS, TILT = range(-125, -94, 5), 30                        # the learner's bowl: `_bowl_turn` picks the turn

WORDS = {
    "en": {"bowl": "a bowl", "trough": "a trough", "saddle": "a saddle", "hill": "a bowl upside down",
           "keypoint": "keypoint ${}$", "kind": "${}$: $\\lambda$ = {} and {}, {}",
           "angle": "direction of the shift", "window": "pixel {}"},
    "vi": {"bowl": "cái bát", "trough": "cái máng", "saddle": "yên ngựa", "hill": "cái bát úp",
           "keypoint": "điểm đặc trưng ${}$", "kind": "${}$: $\\lambda$ = {} và {}, {}",
           "angle": "hướng của phép dịch", "window": "điểm ảnh {}"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- numbers

def _eig(M):
    """Eigenvalues of a symmetric 2x2, larger first, and a unit eigenvector of each (floats)."""
    return Plane.form_axes(M)[::-1]


def _form(M, d):
    (a, b), (_, c) = M
    return a * d[0] * d[0] + 2 * b * d[0] * d[1] + c * d[1] * d[1]


def _units(p):
    """q_1 and q_2 as the pages write them (floats): the whole eigenvectors divided by their length."""
    return [tuple(x / math.hypot(*v) for x in v) for v in (p["v1"], p["v2"])]


def _g(v) -> str:
    return f"{v:g}".replace("-", "−")


def _n(v) -> str:
    """A number as a factor of a written product: negative ones in brackets."""
    return f"({v})" if v < 0 else str(v)


def _frac(v) -> str:
    """A number as LaTeX: whole, or a fraction with its sign in front."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return f"{'-' if v < 0 else ''}\\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _unit_tex(v, factor=1) -> str:
    """`factor` times the unit vector along the whole vector v, as a column with its length outside:
    a root, or a plain number when the length of v is whole."""
    n = v[0] * v[0] + v[1] * v[1]
    root = math.isqrt(n)
    outside = _frac(Fraction(factor, root)) if root * root == n else f"\\tfrac{{{factor}}}{{\\sqrt{{{n}}}}}"
    return f"{outside}\\begin{{bmatrix}} {v[0]} \\\\ {v[1]} \\end{{bmatrix}}"


def _form_tex(a, b, c, x="u", y="v") -> str:
    """a x^2 + 2b x y + c y^2 written out, with the sign of the cross term."""
    def term(k, body, first=False):
        if k == 0:
            return ""
        size = "" if abs(k) == 1 else str(abs(k))
        sign = ("-" if k < 0 else "") if first else (" - " if k < 0 else " + ")
        return f"{sign}{size}{body}"
    return term(a, f"{x}^2", True) + term(2 * b, f"{x}{y}") + term(c, f"{y}^2")


# ---- surfaces in space

def _sp(u, v, z=0.0):
    """A shift (u, v) and a height as a point of the drawing: u goes to the right (the drawing's
    second axis), v comes towards the reader (its first axis), the height goes up."""
    return (float(v), float(u), float(z))


def _check_view(view):
    """Seen from above, the floor must look as the flat pictures do: u to the right, v down the page."""
    u, v = view.page(_sp(1, 0)), view.page(_sp(0, 1))
    assert u[0] > 0.8 and abs(u[1]) < 0.35, u
    assert v[1] < -0.2 and v[0] < 0, v


for _side in (VIEW, *((t, TILT) for t in TURNS)):
    _check_view(View(*_side))


def _space(points, view, room=330, high=110.0):
    """A drawing in space that holds the points, its longer side about `room` pixels."""
    flat = [view.page(q) for q in points]
    wide = max(max(x for x, _ in flat) - min(x for x, _ in flat), max(y for _, y in flat) - min(y for _, y in flat))
    return Space(turn=view.turn, tilt=view.tilt, scale=min(high, room / wide), pad=26, fit=points)


def _mesh_points(at, rows, cols):
    return [[at(i, j) for j in range(cols + 1)] for i in range(rows + 1)]


def _mesh(f, grid, view, color="gray", width=0.9, fill="#ffffff", opacity=0.82):
    """A surface as a net of small faces, the far ones first, so that the near side hides the far side
    a little: each face is filled nearly white and then outlined."""
    ca, sa, se, ce = view._r
    sight = (-sa * ce, -ca * ce, se)
    faces = []
    for i in range(len(grid) - 1):
        for j in range(len(grid[0]) - 1):
            quad = [grid[i][j], grid[i][j + 1], grid[i + 1][j + 1], grid[i + 1][j]]
            centre = [sum(q[k] for q in quad) / 4 for k in range(3)]
            faces.append((sum(s * c for s, c in zip(sight, centre)), quad))
    for _, quad in sorted(faces, key=lambda t: t[0]):
        f.polygon(quad, fill, opacity=opacity, stroke=False)
        f.polygon(quad, color, opacity=0, width=width)
    return f


def _square_surface(coefficients, reach=1.0, height=0.7, cells=8):
    """The surface of a form over the square of shifts from -reach to reach, as high as `height`."""
    a, b, c = coefficients
    top = max(abs(a * x * x + 2 * b * x * y + c * y * y) for x in (-reach, reach) for y in (-reach, 0, reach)) or 1

    def at(i, j):
        u, v = -reach + 2 * reach * j / cells, -reach + 2 * reach * i / cells
        return _sp(u, v, height * (a * u * u + 2 * b * u * v + c * v * v) / top)

    grid = _mesh_points(at, cells, cells)
    view = View(*VIEW)
    return _mesh(_space([q for line in grid for q in line], view, room=190), grid, view)


def _bowl_turn(shifts):
    """The turn from which the upright sticks over the shifts stand farthest apart across the page."""
    def apart(turn):
        across = sorted(View(turn, TILT).page(_sp(*d))[0] for d in shifts)
        return min(b - a for a, b in zip(across, across[1:]))
    return max(TURNS, key=apart)


def _bowl(p, top, view, rings=5, spokes=28):
    """The learner's bowl up to the level `top`, as a net of rings (level curves) and spokes. Returns the
    drawing, the scale of the heights, the net, the corners of the floor and the tips of the two axes."""
    (l1, q1), (l2, q2) = _eig(p["M"])
    long, short = math.sqrt(top / l2), math.sqrt(top / l1)
    tall = 0.95 * long / top                                 # the bowl is about as deep as its long half-axis

    def at(i, j):
        r, t = i / rings, 2 * math.pi * j / spokes
        u = r * (long * math.cos(t) * q2[0] + short * math.sin(t) * q1[0])
        v = r * (long * math.cos(t) * q2[1] + short * math.sin(t) * q1[1])
        return _sp(u, v, tall * top * r * r)

    grid = _mesh_points(at, rings, spokes)
    reach = [_sp(s * long * q2[0] + t * short * q1[0], s * long * q2[1] + t * short * q1[1])
             for s in (-1.15, 1.15) for t in (-1.15, 1.15)]
    size = min(max(abs(x) for q in reach for x in q[:2]), 2.2)
    tips = [_sp(size, 0), _sp(0, size)]
    f = _space(grid[-1] + reach + tips, view, room=380, high=90)
    return f, tall, grid, reach, tips


def _floor(f, reach, tips):
    """The floor under a bowl: a faint parallelogram, and the two axes of the shifts."""
    f.polygon([reach[0], reach[1], reach[3], reach[2]], "gray", opacity=0.05, stroke=False)
    for start, tip, name, (dx, dy) in ((_sp(-0.2, 0), tips[0], "u", (12, 2)), (_sp(0, -0.2), tips[1], "v", (-9, 10))):
        f._arrow(f.px(start), f.px(tip), "gray", 1.2, layer=1)
        x, y = f.px(tip)
        f._label((x + dx, y + dy), name, "gray")


def _stick(f, tall, d, value, colour, label, avoid):
    """An upright stick over the shift d, as high as the form's value there, with a dot at both ends."""
    foot, tip = _sp(d[0], d[1]), _sp(d[0], d[1], tall * value)
    f.segment(foot, tip, colour, width=2.4)
    f.point(foot, color=colour, r=2.6, hollow=True)
    f.point(tip, color=colour, r=3.4)
    f.label(tip, label, colour, **f.place(tip, label, avoid, dist=14))


# ---- the overview

def three_surfaces(p, lang="en"):
    """A bowl, a trough and a saddle over the plane of shifts (fixed examples)."""
    w = _w(lang)
    return row(*(_square_surface(s) for s in (BOWL, TROUGH, SADDLE)),
               captions=[w["bowl"], w["trough"], w["saddle"]], gap=34)


# ---- the plane of shifts

def _shift_plane(points, room=300, high=64, margin=1, clear=24):
    x, y, s = fit([(0, 0), *points], room=room, high=high, low=4, margin=margin, clear=clear)
    f = Plane(x, y, y_down=True, scale=s, pad=26)
    step = tick_step(s)
    f.grid(step).axes(names=("u", "v"))
    f.numbers(step)
    return f


MEASURED = ((1, 0), (0, 1), (1, 1))


def measured(p, lang="en"):
    """The brief of checkpoint 1: the three shifts with the error measured at each, and the fourth
    shift, whose error is asked."""
    d4 = tuple(p["d4"])
    f = _shift_plane([*MEASURED, d4], room=300, high=62)
    dots = [(0, 0), *MEASURED, d4]
    f.point((0, 0), color="ink", r=3.0)
    f.label((0, 0), "0", "ink", offset=(-10, -11))
    for d, value in zip(MEASURED, (p["E10"], p["E01"], p["E11"])):
        f.point(d, color="ink", r=4.2)
        f.label(d, str(value), "ink", **f.place(d, str(value), dots, dist=15))
    f.point(d4, color="ink", r=4.6, hollow=True)
    f.label(d4, "?", "ink", **f.place(d4, "?", dots, dist=15))
    return f


def bowl_through_three(p, lang="en"):
    """After checkpoint 1: the learner's surface, the three measured errors as sticks that reach it, and
    the predicted one."""
    values = [p["E10"], p["E01"], p["E11"], p["E4"]]
    shifts = [*MEASURED, tuple(p["d4"])]
    view = View(_bowl_turn(shifts), TILT)
    f, tall, grid, reach, ends = _bowl(p, 1.12 * max(values), view)
    _floor(f, reach, ends)
    _mesh(f, grid, view)
    tops = [_sp(d[0], d[1], tall * e) for d, e in zip(shifts, values)]
    avoid = [(_sp(*d), t) for d, t in zip(shifts, tops)] + tops + ends
    for d, e in zip(MEASURED, values):
        _stick(f, tall, d, e, "ink", str(e), avoid)
    _stick(f, tall, shifts[3], values[3], "green", str(values[3]), avoid)
    return f


# ---- checkpoint 2: the shift you notice least

def _circle(f):
    ring = [(math.cos(2 * math.pi * k / 96), math.sin(2 * math.pi * k / 96)) for k in range(96)]
    f.polygon(ring, "gray", opacity=0, width=1.2, dashed=True)
    return list(zip(ring[::4], ring[4::4] + ring[:1]))


def _unit_plane(scale=92):
    f = Plane((-1.5, 1.5), (-1.5, 1.5), y_down=True, scale=scale, pad=26)
    f.grid(0.5).axes(names=("u", "v"))
    f.numbers(1)
    return f


def unit_shifts(p, lang="en"):
    """The brief of checkpoint 2: the circle of the shifts of length 1, and the two of them whose error
    was measured."""
    f = _unit_plane()
    avoid = _circle(f)
    for d, value in (((1, 0), p["E10"]), ((0, 1), p["E01"])):
        f.vector(d, "ink", width=2.4)
        avoid.append(((0, 0), d))
    for d, value in (((1, 0), p["E10"]), ((0, 1), p["E01"])):
        f.label(d, str(value), "ink", **f.place(d, str(value), avoid, dist=16))
    return f


def around_the_circle(p, lang="en"):
    """After checkpoint 2. Left: q_1 and q_2 on the circle of unit shifts. Right: the error of the unit
    shift at each angle, between lam2 and lam1."""
    w = _w(lang)
    q1, q2 = _units(p)
    l1, l2 = p["lam1"], p["lam2"]
    f = _unit_plane(scale=78)
    avoid = _circle(f)
    for q, colour in ((q1, "blue"), (q2, "orange")):
        f.line((0, 0), q, colour, width=1.0)
    f.right_angle((0, 0), q1, q2, size=10)
    f.vector(q1, "blue", width=3.2).vector(q2, "orange", width=3.2)
    lines = avoid + [((-3 * q[0], -3 * q[1]), (3 * q[0], 3 * q[1])) for q in (q1, q2)]
    for q, colour, name in ((q1, "blue", "q_1"), (q2, "orange", "q_2")):
        f.label(q, name, colour, **f.place(q, name, lines))
    # the error against the angle of the shift, turning from the u axis towards the v axis: a graph in
    # pixels, `at` puts an angle and an error on it
    wide, high, top = 300, 180, 1.16 * l1
    g = Plane((-34, wide + 22), (-24, high + 14), scale=1, pad=6)

    def at(t, e):
        return (wide * t / 360, high * e / top)

    g._arrow(g.px(at(0, 0)), g.px((wide + 14, 0)), "gray", 1.2, layer=1)
    g._arrow(g.px(at(0, 0)), g.px((0, high + 10)), "gray", 1.2, layer=1)
    g.label((0, high + 10), "E", "gray", offset=(-14, 2))
    for value, colour in ((l1, "blue"), (l2, "orange")):
        g.segment(at(0, value), at(360, value), colour, width=1.0, dashed=True)
        g.label(at(0, value), str(value), colour, offset=(-8, 0), anchor="end")
    curve = [at(t, _form(p["M"], (math.cos(math.radians(t)), math.sin(math.radians(t))))) for t in range(0, 361, 3)]
    for a, b in zip(curve, curve[1:]):
        g.segment(a, b, "ink", width=2.0)
    for q, colour, value in ((q1, "blue", l1), (q2, "orange", l2)):
        for sign in (1, -1):
            g.point(at(math.degrees(math.atan2(sign * q[1], sign * q[0])) % 360, value), color=colour, r=3.6)
    for t in (0, 90, 180, 270, 360):
        g.note(at(t, 0), f"{t}°", "gray", offset=(0, 13))
    return row(f, g, captions=["", w["angle"]], gap=30)


# ---- checkpoint 3: the ellipse

def _clipped(poly, a, b, c):
    """The part of a convex polygon where a x + b y <= c (pixels)."""
    out = []
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        s0, s1 = a * x0 + b * y0 - c, a * x1 + b * y1 - c
        if s0 <= 0:
            out.append((x0, y0))
        if (s0 < 0 < s1) or (s1 < 0 < s0):
            t = s0 / (s0 - s1)
            out.append((x0 + t * (x1 - x0), y0 + t * (y1 - y0)))
    return out


def _strip(f, g, at, cell, gap, lang, bands=9):
    """The pixels of a window in a row on the canvas `f`, the first with its top left corner at `at`.
    Each is shaded the way its brightness grows, steeper for a longer gradient, with the arrow of its
    gradient on it, its name over it and the gradient's two numbers under it (the look of
    two-stretches-at-right-angles)."""
    w = _w(lang)
    longest = max(math.hypot(*r) for r in g)
    for k, (ix, iy) in enumerate(g):
        x0, y0 = at[0] + k * (cell + gap), at[1]
        cx, cy = x0 + cell / 2, y0 + cell / 2
        square = [(x0, y0), (x0 + cell, y0), (x0 + cell, y0 + cell), (x0, y0 + cell)]
        size = math.hypot(ix, iy)
        ux, uy = ix / size, iy / size
        reach = cell / 2 * (abs(ux) + abs(uy))                 # the corners lie this far along the gradient
        for j in range(bands):
            lo, hi = -reach + 2 * reach * j / bands, -reach + 2 * reach * (j + 1) / bands
            piece = _clipped(_clipped(square, ux, uy, ux * cx + uy * cy + hi), -ux, -uy, -(ux * cx + uy * cy + lo))
            if len(piece) >= 3:
                mid = (j + 0.5) / bands - 0.5                   # -0.5 at the dark end, 0.5 at the bright end
                f.polygon(piece, grey(0.62 + 0.72 * mid * size / longest), opacity=1, stroke=False)
        length = max(0.2 * cell, 0.44 * cell * size / longest)
        f.arrow((cx - ux * length / 2, cy - uy * length / 2), (cx + ux * length / 2, cy + uy * length / 2), "ink",
                width=2.4)
        f.polygon(square, "gray", opacity=0, width=1.2)
        f.note((cx, y0 - 13), w["window"].format(k + 1), "gray")
        f.label((cx, y0 + cell + 17), f"({_g(ix)}, {_g(iy)})", "ink")


def your_window(p, lang="en"):
    """The brief of checkpoint 3: the window, one shaded pixel per gradient."""
    g = p["G"]
    cell, gap = (96, 24) if len(g) == 3 else (84, 18)
    f = canvas(len(g) * cell + (len(g) - 1) * gap + 12, 30 + cell + 34)
    _strip(f, g, (6, 30), cell, gap, lang)
    return f


def uncertainty(p, lang="en"):
    """After checkpoint 3: the ellipse E = k over the gradients of the window, with its two half-axes
    and the far end."""
    q1, q2 = _units(p)
    long, short = p["long"], p["short"]
    far = (long * q2[0], long * q2[1])
    near = (short * q1[0], short * q1[1])
    grads = [tuple(r) for r in p["G"]]
    outline = Plane.ellipse_points((0, 0), far, near)
    f = _shift_plane([*outline, *grads], room=360, high=60, margin=0, clear=26)
    for r in grads:
        f.vector(r, "gray", width=2.4)
    f.ellipse((0, 0), far, near, "green", opacity=0.12, width=2.0)
    for end, colour in ((far, "orange"), (near, "blue")):      # on top of the gradients, which may lie along them
        f._line(f.px((0, 0)), f.px(end), colour, 3.0, layer=3)
    f.right_angle((0, 0), far, near, size=9)
    f.point(far, color="green", r=4.2)
    avoid = ([((0, 0), r) for r in grads] + [((0, 0), far), ((0, 0), near)]
             + Plane.ellipse_segments((0, 0), far, near))
    mid_far, mid_near = (far[0] / 2, far[1] / 2), (near[0] / 2, near[1] / 2)
    f.label(mid_far, str(long), "orange", **f.place(mid_far, str(long), avoid, dist=12))
    f.label(mid_near, str(short), "blue", **f.place(mid_near, str(short), avoid, dist=12))
    f.label(far, "d", "green", **f.place(far, "d", avoid, dist=14))
    return f


# ---- checkpoint 4: two keypoints

def _patch(H, cell=34):
    """The response around a keypoint as 5x5 grey squares: half of d^T H d, from the darkest to the
    brightest of the patch. The keypoint's own square has a frame."""
    values = {(x, y): _form(H, (x, y)) / 2 for x in range(-2, 3) for y in range(-2, 3)}
    low, high = min(values.values()), max(values.values())
    f = canvas(5 * cell + 12, 5 * cell + 12)
    for (x, y), v in values.items():
        f.swatch((6 + (x + 2) * cell, 6 + (y + 2) * cell), cell, grey((v - low) / (high - low), dark=40))
    c = 6 + 2 * cell
    f.polygon([(c, c), (c + cell, c), (c + cell, c + cell), (c, c + cell)], "ink", opacity=0, width=2.2)
    return f


def two_patches(p, lang="en"):
    """The brief of checkpoint 4: the detector's response around the two keypoints."""
    w = _w(lang)
    return row(_patch(p["HA"]), _patch(p["HB"]),
               captions=[w["keypoint"].format("A"), w["keypoint"].format("B")], gap=44)


def _kind(H, lang):
    (l1, _), (l2, _) = _eig(H)
    w = _w(lang)
    return w["saddle"] if l1 * l2 < 0 else (w["bowl"] if l1 > 0 else w["hill"])


def _levels(H, reach=2.5, scale=52):
    """The level curves of d^T H d around a keypoint, its two eigen-directions, and what kind it is.
    Solid curves: the form is positive there; dashed: negative."""
    (l1, q1), (l2, q2) = _eig(H)
    f = Plane((-reach, reach), (-reach, reach), y_down=True, scale=scale, pad=24)
    f.grid(1).axes(names=("x", "y"))
    big = (l1, q1) if abs(l1) >= abs(l2) else (l2, q2)          # the steeper way is blue, as everywhere
    small = (l2, q2) if big[0] == l1 else (l1, q1)
    for radius in (0.75, 1.5, 2.25):
        if l1 * l2 > 0:
            f.level(H, small[0] * radius * radius, "gray", width=1.5, dashed=l1 < 0)
        else:
            for lam in (l1, l2) if radius < 2 else ():
                f.level(H, lam * (radius * 0.8) ** 2, "gray", width=1.5, dashed=lam < 0)
    for (lam, q), colour in ((big, "blue"), (small, "orange")):
        f.line((0, 0), q, colour, width=1.2)
        f.vector(q, colour, width=3.0)
    lines = [((-4 * q[0], -4 * q[1]), (4 * q[0], 4 * q[1])) for _, q in (big, small)]
    for (lam, q), colour in ((big, "blue"), (small, "orange")):
        text = _g(round(lam))
        f.label(q, text, colour, **f.place(q, text, lines, dist=15))
    return f


def two_keypoints(p, lang="en"):
    """After checkpoint 4: the level curves of the two Hessians with their eigen-directions."""
    w = _w(lang)
    captions = []
    for H, name in ((p["HA"], "A"), (p["HB"], "B")):
        (l1, _), (l2, _) = _eig(H)
        captions.append(w["kind"].format(name, _g(round(l1)), _g(round(l2)), _kind(H, lang)))
    return row(_levels(p["HA"]), _levels(p["HB"]), captions=captions, gap=40)


# ---- numbers the pages need that the variant does not hold

def _keypoint(H, lang):
    (a, b), (_, c) = H
    (l1, _), (l2, _) = _eig(H)
    tr, det = a + c, a * c - b * b
    return {"H": H, "tr": tr, "det": det, "l1": round(l1), "l2": round(l2), "kind": _kind(H, lang),
            "poly": f"\\lambda^2 {'-' if tr > 0 else '+'} {abs(tr)}\\lambda {'+' if det > 0 else '-'} {abs(det)}"}


def show(p, lang="en"):
    """Everything the pages write besides the givens, under `sh`, as whole numbers or LaTeX ready for
    the templates."""
    (a, b), (_, c) = p["M"]
    u, v = p["d4"]
    l1, l2, v1, v2 = p["lam1"], p["lam2"], p["v1"], p["v2"]
    saddle, blob = (p["HA"], p["HB"]) if p["saddle"] == "A" else (p["HB"], p["HA"])
    ks, kb = _keypoint(saddle, lang), _keypoint(blob, lang)
    small, big = sorted((abs(kb["l1"]), abs(kb["l2"])))
    sh = {
        # checkpoint 1
        "b": b, "form": _form_tex(a, b, c), "left": p["E11"] - a - c, "left_sum": f"{p['E11']} - {a} - {c}",
        "E4_sum": f"{a} \\cdot {_n(u)}^2 + 2 \\cdot {_n(b)} \\cdot {_n(u)} \\cdot {_n(v)} + {c} \\cdot {_n(v)}^2",
        "M_slip": [[a, 2 * b], [2 * b, c]], "E11_slip": a + 4 * b + c,
        # checkpoint 2
        "poly": f"\\lambda^2 - {a + c}\\lambda + {a * c - b * b}", "factored": f"(\\lambda - {l1})(\\lambda - {l2})",
        "q1": _unit_tex(v1), "q2": _unit_tex(v2), "form_st": f"{l1}s^2 + {'' if l2 == 1 else l2}t^2",
        "axis_low": "u" if a < c else "v", "E_axis_low": min(a, c), "equal_axes": a == c,
        # checkpoint 3
        "far": _unit_tex(v2, p["long"]), "ratio_tex": _frac(Fraction(p["long"], p["short"])), "windows": len(p["G"]),
        # checkpoint 4
        "A": _keypoint(p["HA"], lang), "B": _keypoint(p["HB"], lang),
        "saddle": ks, "blob": kb, "blob_name": "B" if p["saddle"] == "A" else "A", "r": _frac(Fraction(big, small)),
        "edge": _frac(Fraction(kb["tr"] ** 2, kb["det"])).replace("tfrac", "frac"),
        "edge_sum": f"\\frac{{{_n(kb['tr'])}^2}}{{{kb['det']}}}",
    }
    return {"sh": sh}
