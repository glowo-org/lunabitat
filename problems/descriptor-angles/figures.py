"""Figures of descriptor-angles (D-020).

One colour for one role on every page: blue is the query q, orange the first candidate c_1, teal
the second c_2, purple the third c_3 (known only through two numbers until the after page); gray
marks guides (axes, the dashed gap between two tips, the arc of an angle). In the overview and the
small example, the two or three arrows take the same colours in the same order.

Descriptors with 3 entries are drawn as arrows in space. With 4 entries no drawing of arrows is
honest, so a brief draws them as bars, one group of bars per entry, the way a histogram is drawn.
The after pages use a picture that is honest for any number of entries: two vectors always lie in
one plane through the origin, and in that plane they keep their true lengths and the true angle.

Briefs draw the givens only (the vectors whose entries the page writes); lengths, distances, cosines
and angles are drawn on the after pages, and c_3 only once it is revealed.
"""
import math

from draw import Plane, Space, Widget, fit, row

CANDIDATES = ("orange", "teal", "purple")   # c_1, c_2, c_3
FAINT_ORANGE = "#f6b896"
EXAMPLE = ((8, 6), (1, 6))                  # u and v of checkpoint 1's worked example: 2D, and none of
                                            # 10, sqrt(37), 7, 0.72 is a variant's answer
OVERVIEW = ((4, 1), (2, 3), (8, 4))         # q, a, b of the overview: a is nearer by distance, b by angle
CELL = (2, 5, 3, 1, 0, 1, 4, 2)             # one cell of a SIFT descriptor, 8 gradient directions

# the words drawn in the figures and the words of `show`, by page language (D-021)
WORDS = {
    "en": {"entry": "entry {}", "by_distance": "by distance: the gaps between the tips",
           "by_angle": "by angle: the angles between the arrows", "cosine": "cosine",
           "nearest_distance": "nearest by distance", "nearest_cosine": "nearest by cosine",
           "histogram": "one histogram", "twice": "twice the contrast", "unit": "either one, scaled to length 1",
           "times": {2: "twice", 3: "three times"}},
    "vi": {"entry": "phần tử {}", "by_distance": "theo khoảng cách: khoảng hở giữa các đầu mũi tên",
           "by_angle": "theo góc: góc giữa các mũi tên", "cosine": "cosin",
           "nearest_distance": "gần nhất theo khoảng cách", "nearest_cosine": "gần nhất theo cosin",
           "histogram": "một biểu đồ tần suất", "twice": "độ tương phản gấp đôi",
           "unit": "cả hai, sau khi đưa về độ dài 1", "times": {2: "gấp đôi", 3: "gấp ba"}},
}


# ---- helpers

def _root(n: int) -> str:
    """sqrt(n) as a figure writes it: a whole number when n is a square."""
    r = math.isqrt(n)
    return str(r) if r * r == n else f"√{n}"


def _num(x: float) -> str:
    """A decimal for a label, minus sign included."""
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return s.replace("-", "−")


def _ints(v):
    return [int(t) for t in v]


def _arc(f, a, b, label=None, radius=26, color="gray"):
    """The angle at the origin between a and b, arc and label kept within the shorter arrow."""
    f.angle((0, 0), a, b, color, label, radius, clamp=True)


def _in_plane(length_q, length_c, cos):
    """q along the x axis and c at its true angle above it: the plane the two span."""
    sin = math.sqrt(max(0.0, 1 - cos * cos))
    return (length_q, 0.0), (length_c * cos, length_c * sin)


def _gap(f, a, b, label, avoid, color="gray"):
    """The dashed gap from the tip of a to the tip of b, labelled beside its middle."""
    f.segment(a, b, color, width=1.6, dashed=True)
    if label:
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        f.label(mid, label, "ink", upright=True, **f.place(mid, label, avoid, dist=10))


def _view(tips):
    """The turn and tilt of `Space` that show the arrows best. Only textbook views (x towards you, y to
    the right) where every arrow keeps at least 0.6 of its length, if there are any; among them, the
    arrows far apart on the page, away from the lines of the axes (both halves: an arrow with a
    negative entry runs along the negative half), and the three axes apart. `Space.best_view` weighs
    the positive halves of the axes only, which lets an arrow lie on the negative z axis."""
    def heading(f):
        return math.degrees(math.atan2(f[1], f[0]))

    def apart(a, b, line=False):  # degrees between two directions on the page (between two lines: at most 90)
        d = abs((a - b + 180) % 360 - 180)
        return min(d, 180 - d) if line else d

    views = []
    for tilt in (12, 18, 24, 30):
        for turn in range(-160, -65, 5):
            probe = Space(turn=turn, tilt=tilt, scale=1, pad=0)
            flat = [probe.project(v) for v in tips]
            seen = min(math.hypot(*f) / math.sqrt(sum(t * t for t in v)) for f, v in zip(flat, tips))
            arrows = [heading(f) for f in flat]
            axes = [heading(probe.project(e)) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
            between = min(apart(a, b) for i, a in enumerate(arrows) for b in arrows[i + 1:])
            off_axes = min(apart(a, x, True) for a in arrows for x in axes)
            axes_apart = min(apart(a, b, True) for i, a in enumerate(axes) for b in axes[i + 1:])
            score = 1.5 * min(between, 45) + min(off_axes, 15) + min(axes_apart, 35) + 12 * min(seen, 1.0) - abs(turn + 115) / 5
            views.append((seen >= 0.6, score, turn, tilt))
    _, _, turn, tilt = max(views)
    return {"turn": turn, "tilt": tilt}


def _space(vectors):
    """Arrows from the origin in space, each with its shadow on the floor (dashed, from the origin to
    the point under the tip) and a dashed drop from the tip to that point. `vectors`: (entries,
    colour, name)."""
    tips = [v for v, _, _ in vectors]
    box = []
    for k in range(3):
        lo = min([0] + [v[k] for v in tips])
        hi = max([0] + [v[k] for v in tips])
        box.append((lo - 0.6, hi + 1.0))
    view = _view(tips)
    probe = Space(*box, **view, scale=1, pad=0)
    f = Space(*box, **view, scale=min(64.0, 300 / max(probe.width, probe.height)), pad=24)
    f.floor()
    f.axes()
    lines = []
    for v, colour, _ in vectors:
        foot = (v[0], v[1], 0)
        f.segment((0, 0, 0), foot, "light", width=1.4, dashed=True)
        f.segment(foot, v, "light", width=1.4, dashed=True)
        f.point(foot, color="light", r=2.4)
        lines += [((0, 0, 0), foot), (foot, v)]
    arrows = [((0, 0, 0), v) for v in tips]
    axes = [((box[0][0], 0, 0), (box[0][1], 0, 0)), ((0, box[1][0], 0), (0, box[1][1], 0)),
            ((0, 0, box[2][0]), (0, 0, box[2][1]))]
    for v, colour, _ in vectors:
        f.vector(v, colour, width=2.6)
    for v, colour, name in vectors:
        f.label(v, name, colour, **f.place(v, name, arrows + axes + lines, dist=11))
    return f


def _bars(vectors, unit=20.0, width=18.0, lang="en"):
    """Vectors as bars, one group per entry: bar k of a group is entry i of vector k, up for a
    positive entry, down for a negative one, its value written at its end. `vectors`: (entries,
    colour, name); a legend of the names sits on top."""
    n, k = len(vectors[0][0]), len(vectors)
    group = k * width + (k - 1) * 7
    gap = 30.0
    top = max([1] + [t for v, _, _ in vectors for t in v])
    bottom = min([0] + [t for v, _, _ in vectors for t in v])
    left = 12.0
    W = left + n * group + (n - 1) * gap + 12
    legend = 32.0
    base = 34 + 16 - bottom * unit                    # entry names under the lowest bar, then the baseline
    H = base + top * unit + 18 + legend
    f = Plane(x=(0, W), y=(0, H), scale=1, pad=0)
    f.segment((left - 6, base), (W - 6, base), "gray", width=1.2)
    for i in range(n):
        x0 = left + i * (group + gap)
        f.note((x0 + group / 2, 12), WORDS[lang]["entry"].format(i + 1), "gray")
        for j, (v, colour, _) in enumerate(vectors):
            x = x0 + j * (width + 7)
            h = v[i] * unit
            if v[i]:
                f.polygon([(x, base), (x + width, base), (x + width, base + h), (x, base + h)], colour,
                          opacity=0.75, stroke=False)
            f.label((x + width / 2, base + h + (10 if v[i] >= 0 else -10)), str(v[i]).replace("-", "−"), colour,
                    upright=True)
    # the legend: a small bar and the name of each vector
    x = left
    for v, colour, name in vectors:
        f.polygon([(x, H - 20), (x + 10, H - 20), (x + 10, H - 8), (x, H - 8)], colour, opacity=0.75, stroke=False)
        f.label((x + 15, H - 14), name, colour, anchor="start")
        x += 26 + 8 * len(name.replace("_", ""))
    return f


def _given(p, count):
    """q and the first `count` candidates of the variant, as (entries, colour, name)."""
    out = [(_ints(p["q"]), "blue", "q")]
    for i in range(count):
        out.append((_ints(p[f"c{i + 1}"]), CANDIDATES[i], f"c_{i + 1}"))
    return out


# ---- the overview

def two_rulers(p, lang="en"):
    """A query and two stored descriptors in the plane: by the gap between the tips a is nearer, by
    the angle b is. The same three arrows twice, one ruler on each."""
    q, a, b = OVERVIEW
    panels = []
    for ruler in ("distance", "angle"):
        f = Plane(x=(-1, 9), y=(-1, 5), scale=24, pad=16)
        f.grid().axes()
        arrows = [((0, 0), q), ((0, 0), a), ((0, 0), b)]
        if ruler == "distance":
            f.segment(q, a, "gray", width=1.6, dashed=True)
            f.segment(q, b, "gray", width=1.6, dashed=True)
            arrows += [(q, a), (q, b)]
        else:
            f.angle((0, 0), q, a, "orange", radius=40)
            f.angle((0, 0), q, b, "teal", radius=64)
        for v, colour in ((q, "blue"), (a, "orange"), (b, "teal")):
            f.vector(v, colour, width=2.4)
        for v, colour, name in ((q, "blue", "q"), (a, "orange", "a"), (b, "teal", "b")):
            f.label(v, name, colour, **f.place(v, name, arrows))
        panels.append(f)
    w = WORDS[lang]
    return row(*panels, gap=36, captions=[w["by_distance"], w["by_angle"]])


# ---- checkpoint 1: one pair

def your_pair(p, lang="en"):
    """The query and the first candidate: arrows in space for 3 entries, bars for 4."""
    vectors = _given(p, 1)
    return _space(vectors) if p["n"] == 3 else _bars(vectors, lang=lang)


def example_pair(p):
    """The worked example u = (8, 6), v = (1, 6): two lengths, the gap between the tips, the angle."""
    u, v = EXAMPLE
    f = Plane(x=(-1, 9), y=(-1, 8), scale=28, pad=18)   # y to 8: the name of the y axis stays clear of v
    f.grid().axes()
    f.numbers()
    _arc(f, u, v, "\\theta", radius=34)
    f.vector(u, "blue", width=2.6).vector(v, "orange", width=2.6)
    drawn = [((0, 0), u), ((0, 0), v), (u, v)]
    _gap(f, u, v, None, drawn)
    f.label(((u[0] + v[0]) / 2, u[1]), "7", "ink", offset=(0, -12), upright=True)   # just above the gap
    f.label(u, "u", "blue", **f.place(u, "u", drawn))
    f.label(v, "v", "orange", **f.place(v, "v", drawn))
    # each length beside its own arrow: under u, outside the triangle; inside it beside v, clear of the y axis
    f.label((u[0] * 0.5, u[1] * 0.5), "10", "blue", offset=(10, 13), upright=True, anchor="start")
    f.label((v[0] * 0.7, v[1] * 0.7), "√37", "orange", offset=(10, 0), upright=True, anchor="start")
    return f


def _measures(q, c):
    """Squared lengths of q and c, the squared distance and the cosine."""
    nq2, nc2 = sum(t * t for t in q), sum(t * t for t in c)
    dot = sum(a * b for a, b in zip(q, c))
    d2 = sum((a - b) ** 2 for a, b in zip(q, c))
    return nq2, nc2, d2, dot / math.sqrt(nq2 * nc2)


def _plane(f, q2, c2, cos, colour, name, gap_label, extra_avoid=()):
    """Draw q (blue, along x) and a candidate at its true angle on the plane f, with the gap and the
    arc (unlabelled: the caption says what it is)."""
    Q, C = _in_plane(math.sqrt(q2), math.sqrt(c2), cos)
    _arc(f, Q, C, None, radius=24)
    f.vector(Q, "blue", width=2.4).vector(C, colour, width=2.4)
    drawn = [((0, 0), Q), ((0, 0), C), (Q, C), *extra_avoid]
    _gap(f, Q, C, gap_label, drawn)
    f.label(Q, "q", "blue", **f.place(Q, "q", drawn))
    f.label(C, name, colour, **f.place(C, name, drawn))
    return Q, C


def your_plane(p):
    """q and c_1 in the plane they span: their lengths along the arrows, the gap between the tips, the
    angle at the origin."""
    q, c = _ints(p["q"]), _ints(p["c1"])
    q2, c2, d2, cos = _measures(q, c)
    Q, C = _in_plane(math.sqrt(q2), math.sqrt(c2), cos)
    x, y, s = fit([(0, 0), Q, C], room=300, high=80, low=20, margin=0.5, clear=30)
    f = Plane(x, y, scale=s, pad=22)
    f.grid()
    _arc(f, Q, C, "\\theta", radius=30)
    f.vector(Q, "blue", width=2.6).vector(C, "orange", width=2.6)
    drawn = [((0, 0), Q), ((0, 0), C), (Q, C)]
    _gap(f, Q, C, _root(d2), drawn)
    f.label(Q, "q", "blue", **f.place(Q, "q", drawn))
    f.label(C, "c_1", "orange", **f.place(C, "c_1", drawn))
    _lengths(f, Q, C, q2, c2, "orange")
    return f


def _lengths(f, Q, C, q2, c2, colour):
    """The two lengths beside the middles of q (under it) and c (on its side away from q), outside the triangle."""
    f.label((Q[0] / 2, 0), _root(q2), "blue", offset=(0, 14), upright=True)
    size = math.hypot(*C)
    nx, ny = -C[1] / size, C[0] / size     # the side of c away from q, which lies along +x
    f.label((C[0] / 2, C[1] / 2), _root(c2), colour, offset=(nx * 16, -ny * 16), upright=True,
            anchor="end" if nx < -0.3 else "middle")


def _times(p):
    """The factor of the longer copy of c_1 on the after page: 2, or 3 where the tip of 2c_1 happens to
    be exactly as far from the tip of q as the tip of c_1 (then the gap would seem not to change)."""
    q, c = _ints(p["q"]), _ints(p["c1"])
    _, _, d2, _ = _measures(q, c)
    _, _, d2_twice, _ = _measures(q, [2 * t for t in c])
    return 2 if d2_twice != d2 else 3


def doubled(p):
    """c_1 and a longer copy of it, each with q in their plane, side by side at one scale: the same
    angle, another gap. Two panels, so that each gap has room for its label."""
    q, c = _ints(p["q"]), _ints(p["c1"])
    k = _times(p)
    q2, c2, d2, cos = _measures(q, c)
    _, _, dk2, _ = _measures(q, [k * t for t in c])
    Q, C = _in_plane(math.sqrt(q2), math.sqrt(c2), cos)
    Ck = (k * C[0], k * C[1])
    x, y, s = fit([(0, 0), Q, Ck], room=260, high=60, low=14, clear=30)
    panels = []
    for tip, gap, name, wide in ((C, d2, "c_1", False), (Ck, dk2, f"{k}c_1", True)):
        f = Plane(x, y, scale=s, pad=20)
        f.grid()
        _arc(f, Q, C, "\\theta", radius=30)
        if wide:
            f.vector(Ck, FAINT_ORANGE, width=5)
        f.vector(Q, "blue", width=2.6).vector(C, "orange", width=2.6)
        drawn = [((0, 0), Q), ((0, 0), tip), (Q, tip)]
        _gap(f, Q, tip, _root(gap), drawn)
        f.label(Q, "q", "blue", **f.place(Q, "q", drawn))
        if wide:
            f.label(Ck, name, "orange", **f.place(Ck, name, drawn))
        else:
            f.label(C, name, "orange", **f.place(C, name, drawn))
        panels.append(f)
    return row(*panels, gap=30)


def drag_pair(p, lang="en"):
    """Two arrows to drag, with their dot product and angle: other numbers than the variant's (2D)."""
    q, c = (4, 1), (1, 2)
    f = Plane(x=(-6, 6), y=(-6, 6), scale=26, pad=4)
    f.grid().axes()
    _arc(f, q, c)
    f.vector(q, "blue", "q", width=2.6).vector(c, "orange", "c", width=2.6)
    return Widget("vectors", {"a": list(q), "b": list(c), "range": 6, "snap": 0.5, "show": ["angle", "dot"],
                              "names": ["q", "c"]}, f, lang)


# ---- checkpoint 2: three candidates

def your_candidates(p, lang="en"):
    """The query and the two candidates whose entries the page gives; c_3 is not drawn."""
    vectors = _given(p, 2)
    return _space(vectors) if p["n"] == 3 else _bars(vectors, width=16, lang=lang)


def three_planes(p, lang="en"):
    """Each candidate in the plane it spans with q, all at one scale: the gap and the angle side by
    side. c_3 is drawn here, on the after page, once its entries are revealed."""
    q = _ints(p["q"])
    cands = [_ints(p["c1"]), _ints(p["c2"]), _ints(p["c3"])]
    m = [_measures(q, c) for c in cands]
    pts = [(0, 0)]
    for q2, c2, _, cos in m:
        pts += list(_in_plane(math.sqrt(q2), math.sqrt(c2), cos))
    x, y, s = fit(pts, room=200, high=34, low=14, clear=26)
    s_, w = p["show"], WORDS[lang]
    panels, captions = [], []
    for i, ((q2, c2, d2, cos), colour) in enumerate(zip(m, CANDIDATES)):
        f = Plane(x, y, scale=s, pad=16)
        f.grid()
        _plane(f, q2, c2, cos, colour, f"c_{i + 1}", _root(d2))
        panels.append(f)
        marks = []
        if s_["by_distance"] == i + 1:
            marks.append(w["nearest_distance"])
        if s_["by_cosine"] == i + 1:
            marks.append(w["nearest_cosine"])
        captions.append(f"$c_{i + 1}$: {w['cosine']} {_num(cos)}" + "".join(f"; {m}" for m in marks))
    return row(*panels, gap=22, captions=captions)


def unit_planes(p, lang="en"):
    """The same three pairs with every vector scaled to length 1: the gap now depends on the angle only."""
    q = _ints(p["q"])
    panels, captions = [], []
    for i, colour in enumerate(CANDIDATES):
        _, _, _, cos = _measures(q, _ints(p[f"c{i + 1}"]))
        sin = math.sqrt(max(0.0, 1 - cos * cos))
        C = (cos, sin)
        f = Plane(x=(min(-0.25, cos - 0.25), 1.5), y=(-0.25, 1.25), scale=110, pad=12)
        top = max(95.0, math.degrees(math.atan2(sin, cos)) + 15)
        f.turn_arrow((0, 0), 1, -5, top, "light", width=1.2, head=False)
        _arc(f, (1, 0), C, None, radius=26)
        f.vector((1, 0), "blue", width=2.4).vector(C, colour, width=2.4)
        unit = math.sqrt(max(0.0, 2 - 2 * cos))
        f.segment((1, 0), C, "gray", width=1.6, dashed=True)
        # the gap's length outside the circle, on the bisector of the chord: inside it would read as a length of c-hat
        m = ((1 + cos) / 2, sin / 2)
        r = 1.13 / math.hypot(*m)
        f.label((m[0] * r, m[1] * r), _num(unit), "ink", anchor="start", upright=True)
        # the names outside the circle too: q-hat under the tip of q, c-hat a little past its tip, turned
        # further than the gap's label so that the two keep apart at thin angles
        f.label((1, 0), "\\hat{q}", "blue", offset=(12, 15), anchor="start")
        t = math.atan2(sin, cos) + math.radians(12)
        f.label((1.17 * math.cos(t), 1.17 * math.sin(t)), f"\\hat{{c}}_{i + 1}", colour)
        panels.append(f)
        captions.append(f"$c_{i + 1}$: {WORDS[lang]['cosine']} {_num(cos)}")
    return row(*panels, gap=22, captions=captions)


def contrast(p, lang="en"):
    """One cell of a SIFT descriptor (8 gradient directions), the same cell with twice the contrast,
    and both scaled to length 1: the same bars."""
    h = list(CELL)
    length = math.sqrt(sum(t * t for t in h))
    panels = []
    # in ink: the colours of q and the candidates have no role here
    for values, colour, unit in ((h, "ink", 9.0), ([2 * t for t in h], "ink", 9.0),
                                 ([t / length for t in h], "gray", 120.0)):
        width, gap = 14.0, 5.0
        W = 8 * width + 7 * gap + 16
        top = 2 * max(h) * 9.0
        f = Plane(x=(0, W), y=(0, top + 30), scale=1, pad=0)
        base = 8.0
        f.segment((4, base), (W - 4, base), "gray", width=1.2)
        for i, v in enumerate(values):
            x0 = 8 + i * (width + gap)
            if v:
                f.polygon([(x0, base), (x0 + width, base), (x0 + width, base + v * unit), (x0, base + v * unit)],
                          colour, opacity=0.55, stroke=False)
        panels.append(f)
    w = WORDS[lang]
    return row(*panels, gap=30, captions=[w["histogram"], w["twice"], w["unit"]])


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def _root_tex(n: int) -> str:
    r = math.isqrt(n)
    return str(r) if r * r == n else rf"\sqrt{{{n}}}"


def show(p, lang="en"):
    """The longer copy of c_1 on the after page of checkpoint 1: its factor (and the word for it in the
    page's language), entries, dot product with q and distance to q."""
    k = _times(p)
    q, c = _ints(p["q"]), _ints(p["c1"])
    scaled = [k * t for t in c]
    _, _, d2, _ = _measures(q, scaled)
    return {"times": k, "times_word": WORDS[lang]["times"][k], "scaled": scaled,
            "scaled_dot": sum(a * b for a, b in zip(q, scaled)), "scaled_dist": _root_tex(d2)}
