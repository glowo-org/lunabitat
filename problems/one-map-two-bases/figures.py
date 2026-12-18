"""Figures of one-map-two-bases (D-020).

One colour for one role on every page: blue is the first basis vector of a pair (u, the x axis of
a camera), orange the second (v, the y axis), teal the third (the z axis); purple is a shape that
a map carries (a cell of a grid) and what belongs to the map itself (the axis of a turn); green is a
point that a map carries (q and where it lands); gray marks guides and what was there before
(dashed). The colour figures of checkpoints 1 and 2 are drawn in ink: there red, green and blue
are the data (the channels of a pixel, the swatches), and the coordinates of a pixel in another
basis are gray bars. In the matrix figure of checkpoint 3 a row keeps its colour when its entries
move, and an entry that changed its sign is red.

Briefs draw the givens only: neither a coordinate, nor a converted pixel, nor a converted
rotation, nor where the basis vectors or the point of checkpoint 4 land.
"""
import math
from fractions import Fraction

from draw import Plane, Space, canvas, fit, matrix, row, tick_step

# fixed example numbers, none of them a variant's (variants.py keeps them out)
YCOCG = [[1, 1, -1], [1, 0, 1], [1, -1, -1]]     # the worked example of checkpoint 1: its basis as columns
EX_PIXEL = (0.8, 0.45, 0.2)                      # the pixel of checkpoint 2's strip, as fractions of full light
EX_LUMA = (0.25, 0.5, 0.25)
EX_FACTORS = (0, 0.25, 0.75, 1, 1.5)             # none of the variants' 1/2, 2, 3, -1
OVERVIEW_A = [[3, -2], [-1, 2]]                  # the map of the overview and of checkpoint 4's example
OVERVIEW_U, OVERVIEW_V = (1, 1), (-2, 1)         # its own basis: A u = u, A v = 4 v
OVERVIEW_D = [[1, 0], [0, 4]]                    # so this is its matrix in that basis
CHANNELS = ("red", "green", "blue")

# the axes x, y, z of each camera convention, as (right, up, forward) of the camera
AXES = {
    "cv": [[1, 0, 0], [0, -1, 0], [0, 0, 1]],
    "gl": [[1, 0, 0], [0, 1, 0], [0, 0, -1]],
    "ros": [[0, 0, 1], [-1, 0, 0], [0, 1, 0]],
}
NAMES = {"cv": "OpenCV", "gl": "OpenGL", "ros": "ROS"}  # names of software: the same in every language

WORDS = {
    "en": {"pixel_x": "your pixel $x$", "pixel_y": "your pixel $y$", "rgb": "RGB", "coordinates": "luma and chroma",
           "less": "less", "more": "more", "luma": "luma {v}",
           "in_rgb": "RGB", "in_basis": "luma, chroma", "scaled": "chroma × {s}", "back": "RGB again",
           "before": "before", "after": "after",
           "squared": "on squared paper", "ruled": "on paper ruled along $u$ and $v$",
           "right": "right", "left": "left", "up": "up", "down": "down", "forward": "forward",
           "backward": "backward"},
    "vi": {"pixel_x": "điểm ảnh $x$ của bạn", "pixel_y": "điểm ảnh $y$ của bạn", "rgb": "RGB",
           "coordinates": "độ sáng và sắc độ", "less": "ít hơn", "more": "nhiều hơn", "luma": "độ sáng {v}",
           "in_rgb": "RGB", "in_basis": "độ sáng, sắc độ", "scaled": "sắc độ × {s}", "back": "lại RGB",
           "before": "trước", "after": "sau",
           "squared": "trên giấy kẻ ô vuông", "ruled": "trên giấy kẻ dọc theo $u$ và $v$",
           "right": "sang phải", "left": "sang trái", "up": "lên", "down": "xuống", "forward": "về phía trước",
           "backward": "về phía sau"},
}
# which way each axis of a convention points, as words (show() hands them to the pages)
POINTS = {"cv": ("right", "down", "forward"), "gl": ("right", "up", "backward"), "ros": ("forward", "left", "up")}


# ---- helpers

def _apply(M, v):
    return [sum(m * t for m, t in zip(r, v)) for r in M]


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _T(A):
    return [list(r) for r in zip(*A)]


def _minus(text) -> str:
    return str(text).replace("-", "−")


def _num(v) -> str:
    """A number as a figure writes it: whole, or a short decimal (halves)."""
    v = Fraction(v).limit_denominator(1000)
    return _minus(v.numerator if v.denominator == 1 else f"{float(v):g}")


def _pair(v) -> str:
    return "(" + ", ".join(_num(t) for t in v) + ")"


def _rgb(values, full) -> str:
    """A colour for the screen: 0 and below is no light, `full` is all the light a channel has."""
    return "rgb(" + ",".join(str(round(255 * min(1.0, max(0.0, float(v) / full)))) for v in values) + ")"


def _swatch(f, x0, y0, size, fill):
    """A square of colour with a thin frame, its lower left corner at (x0, y0) on a y-up drawing in pixels
    (its upper left corner on a canvas)."""
    corners = [(x0, y0), (x0 + size, y0), (x0 + size, y0 + size), (x0, y0 + size)]
    f.polygon(corners, fill, opacity=1, stroke=False)
    f.polygon(corners, "gray", opacity=0, width=1)


def _bars(values, title, full, below=0.0, names=("R", "G", "B"), colours=CHANNELS, swatch=None, level=None):
    """Three numbers as bars, with a title over them; a bar under the line is negative. Drawn in
    pixels: `full` is the value of the tallest bar a row of panels has, `below` the lowest value under
    the line, so that the panels of a row share one scale and one base line. `swatch` (values, white)
    adds the colour as a square, where `white` is the value shown as full light; `level` (value, text)
    a dashed line across the bars."""
    tall, width, gap = 84.0, 28.0, 10.0
    under = below / full * tall
    base = 28 + under + (16 if under else 0)
    top = base + tall + 20
    left = 74 if swatch else 14
    span = 3 * width + 2 * gap
    f = Plane(x=(0, left + span + 14 + (52 if level else 0)), y=(0, top + 24), scale=1, pad=0)
    f.label((left + span / 2 if not swatch else (left + span) / 2 + 4, top + 11), title, "ink", upright=True)
    if swatch:
        _swatch(f, 8, base + 10, 52, _rgb(swatch[0], swatch[1]))
    f.segment((left - 6, base), (left + span + 6, base), "gray", width=1.2)
    for k, v in enumerate(values):
        x0 = left + k * (width + gap)
        h = float(v) / full * tall
        if v:
            f.polygon([(x0, base), (x0 + width, base), (x0 + width, base + h), (x0, base + h)], colours[k], opacity=0.8,
                      stroke=False)
        f.label((x0 + width / 2, base + h + (11 if v >= 0 else -11)), _num(v), "ink", upright=True)
        f.label((x0 + width / 2, 10), names[k], colours[k] if colours[k] != "gray" else "ink")
    if level:  # the line stops short of a bar whose number it would cross (dashes beside a number read as a minus)
        y = base + float(level[0]) / full * tall
        cuts = [left - 8]
        for k, v in enumerate(values):
            at = base + float(v) / full * tall + (11 if v >= 0 else -11)
            if abs(at - y) < 12:
                x0 = left + k * (width + gap)
                cuts += [x0 - 3, x0 + width + 3]
        cuts.append(left + span + 8)
        for a, b in zip(cuts[::2], cuts[1::2]):
            f.segment((a, y), (b, y), "ink", width=1.1, dashed=True)
        f.note((left + span + 12, y), level[1], "ink", anchor="start")
    return f


def _scale(*lists):
    """`full` and `below` for a row of bar panels that share one scale."""
    flat = [float(v) for values in lists for v in values]
    return max(max(map(abs, flat)), 1.0), max(0.0, -min(flat))


def _cell(u, v, D=None):
    """The corners of one cell of the grid of u and v (the points a u + b v with a and b between 0 and
    1), after the map whose matrix in that basis is D (None: as it is)."""
    out = []
    for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
        if D:
            a, b = D[0][0] * a + D[0][1] * b, D[1][0] * a + D[1][1] * b
        out.append((a * u[0] + b * v[0], a * u[1] + b * v[1]))
    return out


# ---- the overview: one map on two kinds of paper

def two_grids(p, lang="en"):
    """The example map on squared paper and on paper ruled along its own basis: one cell of the ruled
    paper before (dashed) and after (purple), the same two shapes in both panels; only the ruling differs."""
    w = WORDS[lang]
    u, v = OVERVIEW_U, OVERVIEW_V
    before, after = _cell(u, v), _cell(u, v, OVERVIEW_D)
    panels = []
    for ruled in (False, True):
        f = Plane(x=(-8, 3), y=(-2, 6), scale=27, pad=14)
        if ruled:
            f.sheet(u, v, opacity=0.32)
        else:
            f.grid()
        f.polygon(after, "purple", opacity=0.16)
        f.polygon(before, "gray", opacity=0.14, dashed=True, width=1.4)
        if ruled:
            f.vector(u, "blue", width=2.6)
            f.vector(v, "orange", width=2.6)
            f.label(u, "u", "blue", offset=(11, -4))
            f.label(v, "v", "orange", offset=(-4, 14))
        f.point((0, 0), color="gray", r=3)
        panels.append(f)
    return row(*panels, captions=[w["squared"], w["ruled"]], gap=36)


# ---- checkpoint 1: into luma and chroma

def _axis_strips(P, lang="en"):
    """The three basis vectors of a luma-chroma space as strips of swatches: along the grey axis from
    dark to light, along a chroma axis mid grey minus and plus the basis vector."""
    w = WORDS[lang]
    cols = _T(P)
    size, gap, left, pitch = 46, 6, 150, 70
    room = max(60, 20 + 8 * len(w["more"]))  # for the word at the right end of the arrow
    f = canvas(left + 5 * (size + gap) + room, 3 * pitch + 12)
    steps = (-1, -0.5, 0, 0.5, 1)
    for k, col in enumerate(cols):
        y = 10 + k * pitch
        f.note((8, y + size / 2), f"$p_{k + 1} = {_pair(col)}$", "ink", anchor="start")
        reach = max(abs(t) for t in col)
        for n, t in enumerate(steps):
            if k == 0:
                colour = [0.5 + 0.4 * t] * 3
            else:
                colour = [0.5 + t * c / (2 * reach) for c in col]
            _swatch(f, left + n * (size + gap), y, size, _rgb(colour, 1))
        x0, x1 = left, left + 5 * (size + gap) - gap
        f.arrow((x0, y + size + 9), (x1 + 14, y + size + 9), "gray", width=1.2)
        f.note((x0 - 6, y + size + 9), w["less"], "gray", anchor="end")
        f.note((x1 + 20, y + size + 9), w["more"], "gray", anchor="start")
    return f


def example_axes(p, lang="en"):
    """The basis of YCoCg, the worked example."""
    return _axis_strips(YCOCG, lang)


def your_axes(p, lang="en"):
    """The basis of the variant's colour space (given)."""
    return _axis_strips(p["colour"]["P"], lang)


def your_pixel(p, lang="en"):
    """The pixel of checkpoint 1 (given), as a colour and as its three numbers."""
    x = p["colour"]["x"]
    full, below = _scale(x)
    return _bars(x, WORDS[lang]["pixel_x"], full, below, swatch=(x, max(x)))


def two_lists(p, lang="en"):
    """The same pixel as RGB numbers and as coordinates in the variant's basis."""
    w = WORDS[lang]
    x, c = p["colour"]["x"], p["colour"]["show"]["c"]
    full, below = _scale(x, c)
    return row(_bars(x, w["rgb"], full, below, swatch=(x, max(x))),
               _bars(c, w["coordinates"], full, below, names=("c_1", "c_2", "c_3"), colours=("gray",) * 3),
               between="=", gap=40)


def recipe(p, lang="en"):
    """The pixel built from its coordinates: the grey part, then the two chroma parts, add up to it."""
    sh, P = p["colour"]["show"], p["colour"]["P"]
    x, c = p["colour"]["x"], sh["c"]
    cols = _T(P)
    parts = [[c[k] * t for t in cols[k]] for k in range(3)]
    full, below = _scale(x, *parts)

    def title(k):
        size = "" if abs(c[k]) == 1 else str(abs(c[k])) + r"\,"
        return f"${'−' if c[k] < 0 else ''}{size}p_{k + 1}$"

    return row(_bars(parts[0], title(0), full, below), _bars(parts[1], title(1), full, below),
               _bars(parts[2], title(2), full, below), _bars(x, "$x$", full, below, swatch=(x, max(x))),
               between=["+", "+", "="], gap=30)


# ---- checkpoint 2: less colour, same brightness

def saturation_strip(p, lang="en"):
    """One example pixel with its two chroma coordinates multiplied by several factors s (in YCoCg)."""
    luma = sum(a * b for a, b in zip(EX_LUMA, EX_PIXEL))
    size, gap = 64, 14
    f = canvas(len(EX_FACTORS) * (size + gap) - gap + 16, size + 34)
    for n, s in enumerate(EX_FACTORS):
        colour = [s * v + (1 - s) * luma for v in EX_PIXEL]
        x0 = 8 + n * (size + gap)
        _swatch(f, x0, 4, size, _rgb(colour, 1))
        f.note((x0 + size / 2, size + 20), f"$s = {s:g}$", "ink")
    return f


def second_pixel(p, lang="en"):
    """The pixel of checkpoint 2 (given)."""
    y = p["colour"]["y"]
    full, below = _scale(y)
    return _bars(y, WORDS[lang]["pixel_y"], full, below, swatch=(y, max(y)))


def in_act_back(p, lang="en"):
    """The pixel y through the three steps: into luma and chroma, the chroma scaled, back to RGB."""
    w = WORDS[lang]
    colour = p["colour"]
    sh, y = colour["show"], colour["y"]
    s = Fraction(*colour["s"])
    cy = sh["cy"]
    dcy = [cy[0], s * cy[1], s * cy[2]]
    out = sh["out"]
    full, below = _scale(y, cy, dcy, out)
    white = max(y + out)
    names, gray = ("c_1", "c_2", "c_3"), ("gray",) * 3
    return row(_bars(y, "$y$", full, below, swatch=(y, white)),
               _bars(cy, "$P\\,^{-1}y$", full, below, names=names, colours=gray),
               _bars(dcy, "$D\\,P\\,^{-1}y$", full, below, names=names, colours=gray),
               _bars(out, "$P\\,D\\,P\\,^{-1}y$", full, below, swatch=(out, white)),
               captions=[w["in_rgb"], w["in_basis"], w["scaled"].format(s=_num(s)), w["back"]],
               between="→", gap=34)


def before_after(p, lang="en"):
    """The pixel before and after, on one scale, with its luma as a dashed line: each bar's distance
    from the line is multiplied by s."""
    w = WORDS[lang]
    sh, y = p["colour"]["show"], p["colour"]["y"]
    out, luma = sh["out"], sh["luma_y"]
    full, below = _scale(y, out)
    white = max(y + out)
    level = (luma, w["luma"].format(v=_num(luma)))
    return row(_bars(y, w["before"], full, below, swatch=(y, white), level=level),
               _bars(out, w["after"], full, below, swatch=(out, white), level=level), between="→", gap=40)


# ---- checkpoint 3: two camera conventions

VIEW = {"turn": -115, "tilt": 22}
AXIS_COLOURS = ("blue", "orange", "teal")


def _space(v):
    """(right, up, forward) of the camera as a point of the drawing: right towards the reader, forward
    to the right of the page, up the page."""
    return (v[0], v[2], v[1])


def _camera(frame, arrow=None):
    """A camera as the pyramid of what it sees (its tip is the camera, the small triangle marks the top
    of the image), with the three axes of a convention at its tip. `arrow` (a direction in (right, up,
    forward)) adds one more arrow from the tip, in purple and a little longer than the axes."""
    reach = 1.7
    corners = [(sx * 0.62, sy * 0.45, 1.25) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]  # (right, up, forward)
    ends = [tuple(reach * t for t in axis) for axis in AXES[frame]]
    drawn = [_space(q) for q in corners + ends + [(0, 0, 0), (0, 0.8, 1.25)]]
    if arrow:
        size = math.sqrt(sum(t * t for t in arrow))
        tip = tuple(2.2 * t / size for t in arrow)
        drawn.append(_space(tip))
    f = Space((-2.4, 2.4), (-2.4, 2.4), (-2.4, 2.4), **VIEW, scale=70, pad=30, fit=drawn)
    base = [_space(q) for q in corners]
    f.polygon(base, "gray", opacity=0.1, width=1.2)
    for q in base:
        f.segment((0, 0, 0), q, "gray", width=1.1)
    f.polygon([_space((-0.22, 0.45, 1.25)), _space((0.22, 0.45, 1.25)), _space((0, 0.72, 1.25))], "gray", opacity=0.35,
              width=1.0)
    lines = [((0, 0, 0), _space(e)) for e in ends] + [((0, 0, 0), q) for q in base]
    if arrow:
        lines.append(((0, 0, 0), _space(tip)))
    for end, colour, name in zip(ends, AXIS_COLOURS, "xyz"):
        f.arrow((0, 0, 0), _space(end), colour, width=2.6)
        f.label(_space(end), name, colour, **f.place(_space(end), name, lines, dist=11))
    if arrow:
        f.arrow((0, 0, 0), _space(tip), "purple", width=2.4)
    f.point((0, 0, 0), color="ink", r=3.2)
    return f


def example_conventions(p, lang="en"):
    """The same camera with the axes of OpenCV and of OpenGL (the worked example)."""
    return row(_camera("cv"), _camera("gl"), captions=[NAMES["cv"], NAMES["gl"]], gap=44)


def your_conventions(p, lang="en"):
    """The same camera with the axes of the variant's two conventions (given)."""
    src, dst = p["pose"]["src"], p["pose"]["dst"]
    return row(_camera(src), _camera(dst), captions=[NAMES[src], NAMES[dst]], gap=44)


def _turn_axis(N):
    """A whole vector along the axis of the rotation N / den: what N - N^T holds, without a common factor."""
    a = [N[2][1] - N[1][2], N[0][2] - N[2][0], N[1][0] - N[0][1]]
    g = math.gcd(*(abs(t) for t in a)) or 1
    return [t // g for t in a]


def same_axis(p, lang="en"):
    """The axis of the turn: one arrow in space, with its coordinates in the old axes and in the new ones."""
    pose = p["pose"]
    src, dst = pose["src"], pose["dst"]
    a = _turn_axis(pose["N"])
    physical = [sum(AXES[src][k][n] * a[k] for k in range(3)) for n in range(3)]  # a_x x + a_y y + a_z z
    return row(_camera(src, physical), _camera(dst, physical), captions=[NAMES[src], NAMES[dst]], gap=44)


def entries_move(p, lang="en"):
    """R and S R S^-1 as cells: every entry of R is somewhere in the new matrix. A row keeps its colour,
    and an entry whose sign changed is red."""
    pose = p["pose"]
    N, N2, S, den = pose["N"], pose["show"]["N2"], pose["show"]["S"], pose["den"]
    to = [next(i for i in range(3) if S[i][j]) for j in range(3)]      # the old axis j is the new axis to[j]
    sign = [S[to[j]][j] for j in range(3)]
    fills, fills2, red = {}, {}, {}
    for i in range(3):
        for j in range(3):
            fills[(i, j)] = AXIS_COLOURS[i]
            fills2[(to[i], to[j])] = AXIS_COLOURS[i]
            if sign[i] * sign[j] < 0:
                red[(to[i], to[j])] = "red"
    old = matrix([[Fraction(v, den) for v in r] for r in N], cell=(52, 44), fills=fills, label="R =")
    new = matrix([[Fraction(v, den) for v in r] for r in N2], cell=(52, 44), fills=fills2, colors=red, label="R' =")
    return row(old, new, between="→", gap=48)


# ---- checkpoint 4: a map in its own basis

def _own_frame(points, room):
    x, y, s = fit([(0, 0)] + [tuple(q) for q in points], room=room, high=46, low=9, clear=26)
    f = Plane(x, y, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step)
    return f, step


def _own_parts(p):
    own = p["own"]
    sh = own["show"]
    return own["u"], own["v"], sh["A"], sh["D"], sh["x"], sh["land"]


def your_basis(p, lang="en"):
    """The basis u, v of the variant, one cell of its grid shaded, and the point q (givens). Where they
    land is not drawn: the fields ask for it. In the forward mode the grid of u and v is not ruled
    either, or q's (u, v) coordinates could be counted off it; in the reversed mode they are given."""
    u, v, A, D, x, land = _own_parts(p)
    shape = _cell(u, v)
    f, step = _own_frame([u, v, x, (u[0] + v[0], u[1] + v[1])], room=330)
    if p["own"]["mode"] == "reversed":
        f.sheet(u, v, opacity=0.32)
    f.axes()
    f.numbers(step)
    f.polygon(shape, "purple", opacity=0.16, stroke=False)
    arrows = [((0, 0), u), ((0, 0), v)]
    f.vector(u, "blue", width=2.6).vector(v, "orange", width=2.6)
    f.label(u, "u", "blue", **f.place(u, "u", arrows + [x], inside=[shape]))
    f.label(v, "v", "orange", **f.place(v, "v", arrows + [x], inside=[shape]))
    f.point(x, color="green")
    f.label(x, "q", "green", **f.place(x, "q", arrows, inside=[shape]))
    return f


def own_before_after(p, lang="en"):
    """The map on the grid of its own basis: one cell, u, v and q before (dashed, faint) and after."""
    u, v, A, D, x, land = _own_parts(p)
    Au, Av = _apply(A, u), _apply(A, v)
    before, after = _cell(u, v), _cell(u, v, D)
    f, step = _own_frame([u, v, x, land, Au, Av] + after + before, room=420)
    f.sheet(u, v, opacity=0.32)
    f.axes()
    f.numbers(step)
    f.polygon(after, "purple", opacity=0.16)
    f.polygon(before, "gray", opacity=0.14, dashed=True, width=1.4)
    f.arrow((0, 0), u, "#a9c1f5", width=4.5)
    f.arrow((0, 0), v, "#f6b896", width=4.5)
    arrows = [((0, 0), Au), ((0, 0), Av), ((0, 0), u), ((0, 0), v), (x, land)]
    f.vector(Au, "blue", width=2.4).vector(Av, "orange", width=2.4)
    f.arrow(x, land, "gray", width=1.2, dashed=True)
    f.point(x, color="green", hollow=True)
    f.point(land, color="green")
    f.label(Au, "Au", "blue", **f.place(Au, "Au", arrows + [x, land], inside=[after]))
    f.label(Av, "Av", "orange", **f.place(Av, "Av", arrows + [x, land], inside=[after]))
    f.label(x, "q", "green", **f.place(x, "q", arrows, inside=[after]))
    f.label(land, "Aq", "green", **f.place(land, "Aq", arrows))
    return f


# ---- words and numbers the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    """The names of the two conventions of checkpoint 3 and the directions of their axes, in the page's
    language, and the axis of the turn in both conventions; whether the map of checkpoint 4 lands the
    cell on itself."""
    w = WORDS[lang]
    pose = p["pose"]
    src, dst = pose["src"], pose["dst"]
    a = _turn_axis(pose["N"])
    return {"src_name": NAMES[src], "dst_name": NAMES[dst],
            "src_axes": [w[d] for d in POINTS[src]], "dst_axes": [w[d] for d in POINTS[dst]],
            "turn_axis": a, "turn_axis_new": _apply(pose["show"]["S"], a),
            # checkpoint 4: a swap of u and v that lands the cell on itself, so the faint arrows lie under the new ones
            "own_same_cell": p["own"]["show"]["D"] == [[0, 1], [1, 0]]}
