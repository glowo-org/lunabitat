"""Figures of columns-of-a-matrix (D-020).

One colour for one role on every page: blue is e_1 and the first column, orange e_2 and the second,
teal e_3 and the third; green is a point that is carried along (x and Ax, Q and where it lands, the
far corner of the box); purple is something derived (the point (1, 1), the entry a row and a column
share, the shape on the sheet, the points a drawing cannot tell apart); red is a mistake. Two
figures stand apart: in `rubber_sheet` u is purple and v teal, and in the wire diagrams only the
channels carry red, green and blue. Briefs draw the givens only: what a field asks for is drawn on
after pages.
"""
import math

from draw import Plane, Space, Widget, fit, row, tick_step

EXAMPLE = [[2, 1], [-1, 3]]  # the worked example of checkpoint 1 (variants.py keeps it out of A)
EXAMPLE_X = [3, -2]
SHEET = [[2, -1], [1, 1]]    # the map of the overview's house and of checkpoint 2's rubber sheet
CHANNELS = ("red", "green", "blue")
# the words drawn inside the colour figures, by page language (D-021); the R, G, B under the bars stay
WORDS = {
    "en": {"red": "red", "green": "green", "blue": "blue", "wavelength": "wavelength of the light →",
           "pixels": "{} pixels", "red light": "red light", "a lot": "a lot", "a little": "a little",
           "pure": "pure {}", "pure corrected": "pure {}, corrected", "your raw": "your raw pixel",
           "raw": "raw", "corrected": "corrected", "grey raw": "grey, raw", "grey corrected": "grey, corrected"},
    "vi": {"red": "đỏ", "green": "xanh lục", "blue": "xanh lam", "wavelength": "bước sóng của ánh sáng →",
           "pixels": "{}", "red light": "ánh sáng đỏ", "a lot": "mạnh", "a little": "yếu",
           "pure": "{} thuần", "pure corrected": "{} thuần, sau hiệu chỉnh", "your raw": "điểm ảnh thô của bạn",
           "raw": "thô", "corrected": "sau hiệu chỉnh", "grey raw": "xám, thô", "grey corrected": "xám, sau hiệu chỉnh"},
}
FAINT = {"blue": "#a9c1f5", "orange": "#f6b896"}  # a column under the walk that goes along it
F_SHAPE = [[0.2, 0.1], [0.2, 0.9], [0.8, 0.9], [0.8, 0.7], [0.4, 0.7], [0.4, 0.58], [0.7, 0.58], [0.7, 0.4],
           [0.4, 0.4], [0.4, 0.1]]  # a letter F inside the unit square: it shows a flip


# ---- helpers

def _apply(M, v):
    return [sum(m * t for m, t in zip(r, v)) for r in M]


def _columns(M):
    return [[r[c] for r in M] for c in range(len(M[0]))]


def _times(n, name):
    return ("" if n == 1 else "-" if n == -1 else str(n)) + name


def _pair(v):
    return "(" + ", ".join(str(t) for t in v).replace("-", "−") + ")"


def _sheet(f, m1, m2, opacity=0.2):
    """The grid that the columns m1 and m2 draw, across the whole plane: the sheet after the map. Where
    its lines would be closer than 3 pixels, only every n-th line of both families."""
    det = m1[0] * m2[1] - m1[1] * m2[0]
    gap = abs(det) / max(math.hypot(*m1), math.hypot(*m2)) * f.s
    n = max(1, math.ceil(3 / gap))
    far = 0.0
    for cx in (f.x0, f.x1):
        for cy in (f.y0, f.y1):
            far = max(far, abs(cx * m2[1] - cy * m2[0]) / abs(det), abs(m1[0] * cy - m1[1] * cx) / abs(det))
    f.grid_image([[m1[0], m2[0]], [m1[1], m2[1]]], step=n, reach=math.ceil(far / n) + 1, opacity=opacity)


def _before_after(coefficients, columns, names, point, image):
    """Two planes: the walk to a point along e_1 and e_2 on the unit squares, and the same walk along the
    two columns of a matrix on the sheet they draw. `names` are the columns', `point` and `image` the
    labels of the point and of where it lands. The two arrows themselves lie faint under the walk."""
    c, (m1, m2) = coefficients, columns
    i, j = (min(0, c[0]), max(0, c[0])), (min(0, c[1]), max(0, c[1]))  # the cells the walk goes round
    one = (0, 1)                                                       # and the first cell, drawn as well

    x, y, s = fit([(i[0], j[0]), (i[1], j[1]), (1, 1)], room=150, high=26, clear=22)
    left = Plane(x, y, scale=s, pad=24)
    left.grid().axes()
    left.lattice((1, 0), (0, 1), i, j)
    left.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], "blue", opacity=0.12, stroke=False)
    left.vector([1, 0], FAINT["blue"], width=5).vector([0, 1], FAINT["orange"], width=5)
    left.walk([(c[0], [1, 0], "blue", _times(c[0], "e_1")), (c[1], [0, 1], "orange", _times(c[1], "e_2"))],
              avoid=[((0, 0), (1, 0)), ((0, 0), (0, 1))], end=("green", point))

    corner = [m1[0] + m2[0], m1[1] + m2[1]]
    probe = Plane()
    reach = probe.lattice(m1, m2, i, j) + probe.lattice(m1, m2, one, one)
    x, y, s = fit(reach, room=330, high=24, low=5.5, clear=20)
    right = Plane(x, y, scale=s, pad=24)
    _sheet(right, m1, m2)
    right.axes()
    right.numbers(tick_step(s))
    right.lattice(m1, m2, i, j)
    right.polygon([(0, 0), m1, corner, m2], "blue", opacity=0.14, stroke=False)
    right.vector(m1, FAINT["blue"], width=5).vector(m2, FAINT["orange"], width=5)
    right.walk([(c[0], m1, "blue", _times(c[0], names[0])), (c[1], m2, "orange", _times(c[1], names[1]))],
               width=1.4 if s < 12 else 1.8, avoid=[((0, 0), m1), ((0, 0), m2)], end=("green", image))
    return row(left, right, between="→", gap=40)


# ---- the overview

def house(p):
    """A house on squared paper, before and after the map SHEET."""
    body = [(0, 0), (2, 0), (2, 2), (1, 3), (0, 2)]
    door = [(1.1, 0), (1.1, 1.1), (1.7, 1.1), (1.7, 0)]
    panels = []
    for M in (None, SHEET):
        f = Plane(x=(-3, 5), y=(-1, 5), scale=28)
        if M:
            f.grid_image(M)
        else:
            f.grid()
        f.axes()
        for shape, opacity in ((body, 0.16), (door, 0.3)):
            f.polygon([_apply(M, q) if M else q for q in shape], "purple", opacity=opacity)
        panels.append(f)
    return row(*panels, between="→", gap=44)


# ---- checkpoint 1: a matrix times a vector

def example_walk(p):
    """The worked example: its two columns as arrows, and Ax as a walk along them."""
    a1, a2 = _columns(EXAMPLE)
    left = Plane(x=(-1, 4), y=(-2, 4), scale=26, pad=22)
    left.grid().axes()
    left.numbers()
    left.vector(a1, "blue", width=2.6).vector(a2, "orange", width=2.6)
    arrows = [((0, 0), a1), ((0, 0), a2)]
    left.label(a1, "a_1", "blue", **left.place(a1, "a_1", arrows))
    left.label(a2, "a_2", "orange", **left.place(a2, "a_2", arrows))
    right = Plane(x=(-1, 8), y=(-10, 1), scale=26, pad=22)
    right.grid().axes()
    right.numbers()
    right.walk([(EXAMPLE_X[0], a1, "blue", _times(EXAMPLE_X[0], "a_1")),
                  (EXAMPLE_X[1], a2, "orange", _times(EXAMPLE_X[1], "a_2"))], width=2.0, end=("green", "Ax"))
    return row(left, right, gap=40)


def your_columns(p):
    """The two columns of the variant's A as arrows (the entries are at most 5 in size)."""
    a1, a2 = p["a1"], p["a2"]
    f = Plane(x=(-6, 6), y=(-6, 6), scale=24, pad=22)
    f.grid().axes()
    f.numbers()
    f.vector(a1, "blue", width=2.6).vector(a2, "orange", width=2.6)
    f.label(a1, "a_1", "blue", **f.place(a1, "a_1", [((0, 0), a1), ((0, 0), a2)]))
    f.label(a2, "a_2", "orange", **f.place(a2, "a_2", [((0, 0), a1), ((0, 0), a2)]))
    return f


def same_recipe(p):
    """x on the basis vectors, and Ax on the columns: the same coefficients."""
    return _before_after(p["x"], [p["a1"], p["a2"]], ("a_1", "a_2"), "x", "Ax")


def drag_the_map(p):
    """The variant's A as a map of the plane to hold: drag where e_1 and e_2 land. The plane is as wide
    as the parallelogram of the two columns needs, so that the letter and the names stay inside."""
    a1, a2 = p["a1"], p["a2"]
    corner = [a1[0] + a2[0], a1[1] + a2[1]]
    reach = max(8, max(abs(t) for t in a1 + a2 + corner) + 2)
    f = Plane(x=(-reach, reach), y=(-reach, reach), scale=170 / reach, pad=2)
    f.grid().grid_image(p["A"]).axes()
    f.polygon([(0, 0), a1, corner, a2], "blue", opacity=0.13, stroke=False)
    f.polygon([_apply(p["A"], q) for q in F_SHAPE], "purple", opacity=0.18)
    f.vector(a1, "blue", width=2.6).vector(a2, "orange", width=2.6)
    return Widget("linear-map", {"matrix": p["A"], "range": reach, "snap": 1, "shape": F_SHAPE,
                                 "names": ["a_1", "a_2"], "readout": ["matrix"]}, f)


# ---- checkpoint 2: from a map to its matrix

def rubber_sheet(p):
    """A linear map keeps linear combinations: the walk u + 2v before and after the map SHEET."""
    u, v = [2, 1], [0, 1]
    panels = []
    for M, names in ((None, ("u", "v", "u + 2v")), (SHEET, ("u'", "v'", "u' + 2v'"))):
        a, b = (_apply(M, u), _apply(M, v)) if M else (u, v)
        f = Plane(x=(-2, 5), y=(-1, 6), scale=30, pad=22)
        if M:
            f.grid_image(M)
        else:
            f.grid()
        f.axes()
        f.vector(a, "purple", names[0], label_at=0.5, side="left")
        side = "left" if M else "right"  # away from the label of the end point
        f.vector(b, "teal", names[1], start=a, label_at=0.5, side=side)
        f.vector(b, "teal", names[1], start=[a[0] + b[0], a[1] + b[1]], label_at=0.5, side=side)
        end = [a[0] + 2 * b[0], a[1] + 2 * b[1]]
        f.point(end, names[2], offset=(11, -9))
        f.point((0, 0), color="gray", r=3)
        panels.append(f)
    return row(*panels, between="→", gap=44)


def your_map(p):
    """What the brief tells about the map: e_1 and the point (1, 1), and where the two land. Neither the
    landing point of e_2 nor that of Q is drawn: the fields ask for them."""
    b1, far, Q = p["b1"], p["corner_far"], p["Q"]
    x, y, scale = fit([(0, 0), b1, far], room=300, high=24, low=16, clear=30)
    right = Plane(x, y, scale=scale, pad=26)
    right.grid().axes()
    right.numbers(tick_step(scale))
    right.vector(b1, "blue", width=2.6)
    right.label(b1, _pair(b1), "blue", **right.place(b1, _pair(b1), [((0, 0), b1), far]))
    right.point(far, color="purple")
    right.label(far, _pair(far), "purple", **right.place(far, _pair(far), [((0, 0), b1)]))

    x, y, _ = fit([(0, 0), (3, 1), Q], room=1)
    left = Plane(x, y, scale=max(scale, 20), pad=26)
    left.grid().axes()
    left.numbers()
    left.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], "blue", opacity=0.12, stroke=False)
    left.vector([1, 0], "blue", width=2.6).vector([0, 1], "orange", width=2.6)
    left.label((0.5, 0), "e_1", "blue", offset=(0, 13))   # |Q's coordinates| are 2 or more: these
    left.label((0, 0.5), "e_2", "orange", offset=(-13, 0))  # three labels are out of its way
    left.point((1, 1), "(1, 1)", "purple", offset=(9, 0))
    left.point(Q, "Q", "green", **left.place(Q, "Q", [(1, 1)]))
    return row(left, right, between="→", gap=44)


def stacked_rows(p):
    """The test with e_1: where the map sends it, and where the matrix with the landing points as rows does."""
    b1, wrong = p["b1"], [p["b1"][0], p["b2"][0]]
    x, y, s = fit([(0, 0), (1, 0), b1, wrong], room=230, high=26, low=16, clear=34)
    wider = math.ceil(44 / s)  # room beside the arrows for the two pairs of coordinates
    f = Plane((x[0] - wider, x[1] + wider), y, scale=s, pad=26)
    f.grid().axes()
    f.numbers(tick_step(s))
    arrows = [((0, 0), b1), ((0, 0), wrong), ((0, 0), (1, 0))]
    f.vector([1, 0], "gray", width=2.2)
    f.label((1, 0), "e_1", "gray", **f.place((1, 0), "e_1", arrows, dist=11))
    f.vector(b1, "blue", width=2.6)
    f.label(b1, _pair(b1), "blue", **f.place(b1, _pair(b1), arrows))
    f.arrow((0, 0), wrong, "red", width=2.2, dashed=True)
    f.label(wrong, _pair(wrong), "red", **f.place(wrong, _pair(wrong), arrows))
    return f


def parallelogram_walk(p):
    """The unit square and the parallelogram it becomes, and Q's walk on both sheets."""
    return _before_after(p["Q"], [p["b1"], p["b2"]], ("b_1", "b_2"), "Q", "BQ")


# ---- checkpoint 3: a colour-correction matrix

def sensor_bands(p, lang="en"):
    """Three overlapping bands: how strongly each kind of pixel reacts along the spectrum."""
    w = WORDS[lang]
    f = Plane(x=(0, 10.6), y=(-0.55, 3.1), scale=44, pad=10)
    f.arrow((0.2, 0), (10.4, 0), "gray", width=1.2)
    f.note((0.2, 0), w["wavelength"], offset=(0, 14), anchor="start")
    bands = (("blue", 3.1), ("green", 5.2), ("red", 7.3))

    def answer(centre, t):
        return 2.4 * math.exp(-((t - centre) ** 2) / (2 * 1.05 ** 2))

    for name, centre in bands:
        curve = [(0.2 + 10.2 * k / 102, answer(centre, 0.2 + 10.2 * k / 102)) for k in range(103)]
        f.polygon([(0.2, 0)] + curve + [(10.4, 0)], name, opacity=0.14, width=1.8)
        f.note((centre, 2.4), w["pixels"].format(w[name]), name, offset=(0, -12))
    light = 7.7
    f.segment((light, 0), (light, answer(7.3, light)), "ink", width=1.2, dashed=True)
    f.note((light, 0), w["red light"], "ink", offset=(0, 14))
    f.point((light, answer(7.3, light)), color="red")
    f.note((light, answer(7.3, light)), w["a lot"], "red", offset=(10, 4), anchor="start")
    f.point((light, answer(5.2, light)), color="green")
    f.note((light, answer(5.2, light)), w["a little"], "green", offset=(10, -8), anchor="start")
    return f


def _rgb(values, full):
    """A colour for the screen: 0 and below is no light, `full` is all the light a channel has."""
    return "rgb(" + ",".join(str(round(255 * min(1.0, max(0.0, v / full)))) for v in values) + ")"


def _pixel(values, title, full=None, white=None):
    """A colour as a swatch and as three bars with its numbers; a bar under the line is negative.
    Drawn in pixels: `full` is the value of the tallest bar. The swatch is shown at full brightness
    (its largest channel fills the screen's), so two swatches compare by hue, not by exposure; with
    `white`, that value is the screen's full brightness instead (a grey then stays grey)."""
    full = full or max(max(map(abs, values)), 1)
    tall, width, gap = 84.0, 30.0, 12.0
    below = max(0.0, -min(values)) / full * tall
    base = 30 + below + (16 if below else 0)
    top = base + tall + 20
    f = Plane(x=(0, 226), y=(0, top + 22), scale=1, pad=0)
    f.note((113, top + 10), title, "ink")
    f.polygon([(8, base + 8), (68, base + 8), (68, base + 68), (8, base + 68)],
              _rgb(values, white or max(max(values), 1)), opacity=1, stroke=False)
    f.polygon([(8, base + 8), (68, base + 8), (68, base + 68), (8, base + 68)], "gray", opacity=0, width=1)
    f.segment((84, base), (84 + 3 * width + 3 * gap, base), "gray", width=1.2)
    for k, (v, name) in enumerate(zip(values, CHANNELS)):
        x0 = 90 + k * (width + gap)
        h = v / full * tall
        if v:
            f.polygon([(x0, base), (x0 + width, base), (x0 + width, base + h), (x0, base + h)], name, opacity=0.8,
                      stroke=False)
        f.label((x0 + width / 2, base + h + (11 if v >= 0 else -11)), str(v).replace("-", "−"), "ink", upright=True)
        f.note((x0 + width / 2, 10), name[0].upper(), name)
    return f


def your_pixels(p, lang="en"):
    """The two raw pixels of the task (givens), as colours and as numbers."""
    w = WORDS[lang]
    return row(_pixel(p["pure"], w["pure"].format(w[p["colour"]])), _pixel(p["raw"], w["your raw"]), gap=36)


def _wires(p, fan_out, lang="en"):
    """Raw channels on the left, corrected ones on the right. `fan_out`: the wires that leave the pure
    colour of the task, with column j on them; otherwise the wires that enter the task's channel, with
    row i. The wires are ink and the one the two fans share is purple: red, green and blue are for the
    channels only."""
    M, j, i = p["M"], p["j"], p["i"]
    w = WORDS[lang]
    f = Plane(x=(0, 330), y=(0, 196), scale=1, pad=0)
    ys = (146, 92, 38)
    xl, xr = 96, 234
    f.note((xl, 182), w["raw"], "ink")
    f.note((xr, 182), w["corrected"], "ink")
    for a in range(3):
        for b in range(3):
            chosen = (a == j) if fan_out else (b == i)
            if not chosen:
                f.segment((xl + 12, ys[a]), (xr - 12, ys[b]), "light", width=1)
    for a in range(3):
        for b in range(3):
            if (a == j) if fan_out else (b == i):
                colour = "purple" if (a == j and b == i) else "ink"
                f.arrow((xl + 12, ys[a]), (xr - 13, ys[b]), colour, str(M[b][a]), width=2.2,
                        label_at=0.74 if fan_out else 0.26, side="left")
    for k, name in enumerate(CHANNELS):
        f.point((xl, ys[k]), color=name, r=8)
        f.point((xr, ys[k]), color=name, r=8)
        f.note((xl - 16, ys[k]), w[name], name, anchor="end")
        f.note((xr + 16, ys[k]), w[name], name, anchor="start")
    return f


def column_fan(p, lang="en"):
    """Where raw `colour` goes: column j on its three wires, and the colour that comes out."""
    w = WORDS[lang]
    return row(_wires(p, True, lang), _pixel(p["column"], w["pure corrected"].format(w[p["colour"]])), gap=20)


def row_fan(p, lang="en"):
    """What the corrected `channel` listens to: row i on its three wires."""
    return _wires(p, False, lang)


def grey_stays(p, lang="en"):
    """A grey pixel through M: every row sums to 1, so it comes out as it went in."""
    grey, w = [5, 5, 5], WORDS[lang]
    return row(_pixel(grey, w["grey raw"], 9, white=9), _pixel(_apply(p["M"], grey), w["grey corrected"], 9, white=9),
               between="→", gap=44)


def corrected_pixel(p, lang="en"):
    """The raw pixel and M times it, bars and swatches on one scale."""
    full, w = max(p["raw"] + p["M_raw"]), WORDS[lang]
    return row(_pixel(p["raw"], w["raw"], full), _pixel(p["M_raw"], w["corrected"], full), between="→", gap=44)


# ---- checkpoint 4: from space to paper

HIDDEN = (0, 1, 0)  # the corner of the box that the view of `_box` hides, in units of the box
VIEW = {"turn": -32, "tilt": 26}


def _box(corner, show, along=None):
    """The box from the origin to `corner` in space, seen so that the origin is its near left corner and
    `corner` its far right one, on top. The three edges behind the box are dashed. `show`: "basis" for
    the three basis vectors at the origin, "walk" for the walk to the corner along three edges, "line"
    for the line through the corner in the direction `along`."""
    c = corner
    box = {"x": (0, c[0] + 1), "y": (0, c[1] + 1.5), "z": (0, c[2] + 1)}
    if show == "line":  # a piece of the line, 3.2 units to either side of the corner, and room for it
        size = math.sqrt(sum(t * t for t in along))
        at = lambda s: tuple(c[k] + s * along[k] / size for k in range(3))
        for k, axis in enumerate("xyz"):
            box[axis] = (min(0, at(-3.2)[k], at(3.2)[k]) - 0.3, max(box[axis][1], at(-3.2)[k], at(3.2)[k]) + 0.3)
    probe = Space(**box, **VIEW, scale=1, pad=0)
    f = Space(**box, **VIEW, scale=min(50.0, 290 / max(probe.width, probe.height)), pad=30)
    # the three axes where they leave the box (inside it they are its edges); y leaves it at the back
    f.arrow((c[0], 0, 0), (c[0] + 1, 0, 0), "gray", "x", width=1.2)
    f.arrow((0, c[1], 0), (0, c[1] + 1.5, 0), "gray", "y", width=1.2, dashed=True)
    f.arrow((0, 0, c[2]), (0, 0, c[2] + 1), "gray", "z", width=1.2)
    for face in ([(0, 0, 0), (c[0], 0, 0), (c[0], 0, c[2]), (0, 0, c[2])],
                 [(c[0], 0, 0), (c[0], c[1], 0), (c[0], c[1], c[2]), (c[0], 0, c[2])],
                 [(0, 0, c[2]), (c[0], 0, c[2]), (c[0], c[1], c[2]), (0, c[1], c[2])]):
        f.polygon(face, "gray", opacity=0.08, stroke=False)
    edges = _edges(c)
    for a, b, hidden in edges:
        f.segment(a, b, "gray", width=1.3, dashed=hidden)
    # what a label keeps clear of: the edges, and the axes as far as their names
    lines = [e[:2] for e in edges] + [((c[0], 0, 0), (c[0] + 1.6, 0, 0)), ((0, c[1], 0), (0, c[1] + 2.1, 0)),
                                      ((0, 0, c[2]), (0, 0, c[2] + 1.6))]
    if show == "walk":
        f.walk([(c[0], (1, 0, 0), "blue", _times(c[0], "e_1")), (c[1], (0, 1, 0), "orange", _times(c[1], "e_2")),
                (c[2], (0, 0, 1), "teal", _times(c[2], "e_3"))], width=2.0, avoid=lines)
    elif show == "basis":
        basis = [((1, 0, 0), "blue", "e_1"), ((0, 1, 0), "orange", "e_2"), ((0, 0, 1), "teal", "e_3")]
        lines += [((0, 0, 0), v) for v, _, _ in basis]
        for v, colour, name in basis:
            f.vector(v, colour, width=2.8)
            f.label(v, name, colour, **f.place(v, name, lines, dist=10))
    else:
        f.segment(at(-3.2), at(3.2), "purple", width=1.8, dashed=True)
        lines.append((at(-3.2), at(3.2)))
        for s in (-1.9, 1.9):  # two more of its points
            f.point(at(s), color="purple", hollow=True, r=4)
    f.point(c, color="green")
    f.label(c, _pair(c), "green", **f.place(c, _pair(c), lines))
    return f


def _edges(c):
    """The twelve edges of the box from the origin to c as (a, b, hidden): from the corner nearer the
    origin, and whether the view of `_box` hides the edge."""
    corners = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]

    def at(q):
        return tuple(s * t for s, t in zip(q, c))

    return [(at(a), at(b), HIDDEN in (a, b)) for a in corners for b in corners
            if a < b and sum(1 for s, t in zip(a, b) if s != t) == 1]


def _paper(p, room=300):
    """The paper with the whole box as the drawing shows it (dashed: the edges that are dashed in
    space), and the lines a label keeps clear of."""
    P, c = p["P"], p["corner"]
    edges = [(_apply(P, a), _apply(P, b), hidden) for a, b, hidden in _edges(c)]
    x, y, s = fit([e[0] for e in edges] + [e[1] for e in edges], room=room, high=26, low=6, clear=26)
    wider = math.ceil(56 / s)  # room beside the box for the labels
    paper = Plane((x[0] - wider, x[1] + wider), y, scale=s, pad=30)
    step = tick_step(s)
    paper.grid(step).axes()
    paper.numbers(step)
    for a, b, hidden in edges:
        paper.segment(a, b, "gray", width=1.3, dashed=hidden)
    return paper, [e[:2] for e in edges]


def box_and_paper(p):
    """The box in space with the basis vectors, and the three arrows the drawing makes of them. The far
    corner's place on the paper is not drawn: a field asks for it."""
    paper = Plane(x=(-5, 5), y=(-5, 5), scale=24, pad=22)
    paper.grid().axes()
    paper.numbers()
    arrows = [((0, 0), p[k]) for k in ("p1", "p2", "p3")]
    for v, colour, name in zip((p["p1"], p["p2"], p["p3"]), ("blue", "orange", "teal"), ("e_1", "e_2", "e_3")):
        paper.vector(v, colour, width=2.6)
        paper.label(v, name, colour, **paper.place(v, name, arrows, dist=11))
    return row(_box(p["corner"], "basis"), paper, between="→", gap=48)


def box_drawn(p):
    """The walk to the far corner, in space and on the paper, and the whole box as the drawing shows it."""
    c = p["corner"]
    paper, outline = _paper(p)
    paper.walk([(c[0], p["p1"], "blue", _times(c[0], "p_1")), (c[1], p["p2"], "orange", _times(c[1], "p_2")),
                (c[2], p["p3"], "teal", _times(c[2], "p_3"))], width=2.0 if paper.s >= 12 else 1.6, avoid=outline)
    paper.point(p["drawn"], color="green")
    paper.label(p["drawn"], _pair(p["drawn"]), "green", **paper.place(p["drawn"], _pair(p["drawn"]), outline))
    return row(_box(c, "walk"), paper, between="→", gap=48)


def same_point(p):
    """What the drawing loses: a line of space through the far corner, all of it drawn on one point.
    Its direction is the one the drawing sends to (0, 0): the cross product of the two rows of P."""
    (a, b, c), (d, e, f) = p["P"]
    n = [b * f - c * e, c * d - a * f, a * e - b * d]
    g = math.gcd(*(abs(t) for t in n))
    paper, outline = _paper(p, room=240)
    paper.point(p["drawn"], color="purple", hollow=True, r=8)
    paper.point(p["drawn"], color="green")
    paper.label(p["drawn"], _pair(p["drawn"]), "green", **paper.place(p["drawn"], _pair(p["drawn"]), outline, dist=16))
    return row(_box(p["corner"], "line", [t // g for t in n]), paper, between="→", gap=48)


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def _thin(u, v):
    """Two arrows less than 15 degrees apart (or apart from opposite): sin^2 < 1/15."""
    det = u[0] * v[1] - u[1] * v[0]
    return 15 * det * det < (u[0] ** 2 + u[1] ** 2) * (v[0] ** 2 + v[1] ** 2)


def show(p, lang="en"):
    """Numbers the pages need, and the names of the task's colours in the page's language."""
    P = p["P"]
    n = [P[0][1] * P[1][2] - P[0][2] * P[1][1], P[0][2] * P[1][0] - P[0][0] * P[1][2],
         P[0][0] * P[1][1] - P[0][1] * P[1][0]]
    g = math.gcd(*n) or 1
    lost = [v // g for v in n]
    w = WORDS[lang]
    return {"thin_a": _thin(p["a1"], p["a2"]), "thin_b": _thin(p["b1"], p["b2"]),
            "lost": lost, "lost_end": [c + d for c, d in zip(p["corner"], lost)],
            "colour_name": w[p["colour"]], "channel_name": w[p["channel"]],
            "negative_names": [w[c] for c in p["negatives"]]}
