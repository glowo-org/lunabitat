"""Figures of build-a-transform (D-020).

One colour for one role on every page: blue is e_1 and where a map sends it (the first column),
orange e_2 and where it lands (the second column); green is a point that is carried along (K, Q and
where they land); purple is a shape on the sheet (the mirror line, the letter F, the stroke and the
writing); gray marks guides (axes, arcs that show a sense or an angle); red is a mistake. Every plane
is drawn in the frame its page gives: `Plane(y_down=True)` for a screen, so a sense "as you see it"
looks that way in the figure. Briefs draw the givens only (the axes, the sense of the turn, the
mirror line, the given points, the stroke, the given matrices' columns); turned or mirrored basis
vectors, landing points, angles and factors are drawn on the after pages.

`draw.py` has no curved arrow: `_arc` draws one from short segments and one arrow.
"""
import math

from draw import Plane, Widget, fit, row, tick_step

FAINT = {"blue": "#a9c1f5", "orange": "#f6b896"}  # e_1 and e_2 where they were, under where they land
# a letter F inside the unit square, as it looks on paper (y up); `_letter` turns it for a screen
F_SHAPE = [[0.2, 0.1], [0.2, 0.9], [0.8, 0.9], [0.8, 0.7], [0.4, 0.7], [0.4, 0.58], [0.7, 0.58], [0.7, 0.4],
           [0.4, 0.4], [0.4, 0.1]]

# the words of the variant and of the figures in each content language (D-021); maths labels stay as they are
VI = {"clockwise": "theo chiều kim đồng hồ", "counter-clockwise": "ngược chiều kim đồng hồ",
      "paper": "tờ giấy", "screen": "màn hình", "up": "hướng lên", "down": "hướng xuống",
      "rises": "đi lên", "falls": "đi xuống"}
WORDS = {
    "en": {"maps": ("a turn", "a mirror", "a turn and a scale", "a shear"),
           "before": "before", "quarter": "after a quarter turn counter-clockwise",
           "the_turn": "the turn: {deg}°, {sense}", "K_on": "$K$ on the {medium}",
           "yours": "your {medium}, $y$ {y}: {sense}", "same_R": "the same $R$ on {medium}, $y$ {y}: {sense}",
           "mirror": "mirror", "mirror_line": "the mirror line {slope} at {deg}°", "Q_on": "$Q$ on the {medium}",
           "turn_T": "the turn $T$ by $2\\varphi$", "your_M": "your mirror $M$",
           "columns": "the columns of ${name}$", "positive": "positive: {sense}",
           "side_1": "side 1", "side": "side {side}, area {area}",
           "after_shear_k": "after a shear along ${axis}$, $k$ = 1", "after_S": "after the shear $S$",
           "shear": "shear", "turn": "turn"},
    "vi": {"maps": ("phép quay", "phép đối xứng", "quay và co giãn", "phép trượt"),
           "before": "trước", "quarter": "quay 90° ngược chiều kim đồng hồ",
           "the_turn": "phép quay: {deg}°, {sense}", "K_on": "$K$ trên {medium}",
           "yours": "{medium} của bạn: {sense}", "same_R": "cùng $R$ trên {medium}: {sense}",
           "mirror": "trục đối xứng", "mirror_line": "trục đối xứng {slope}, nghiêng {deg}°", "Q_on": "$Q$ trên {medium}",
           "turn_T": "phép quay $T$ một góc $2\\varphi$", "your_M": "phép đối xứng $M$ của bạn",
           "columns": "các cột của ${name}$", "positive": "dương: {sense}",
           "side_1": "cạnh 1", "side": "cạnh {side}, diện tích {area}",
           "after_shear_k": "sau phép trượt dọc ${axis}$, $k$ = 1", "after_S": "sau phép trượt $S$",
           "shear": "trượt", "turn": "quay"},
}


def _say(word, lang):
    """A word of the variant (a sense, a medium, a direction, a slope) in the page's language."""
    return VI[word] if lang == "vi" else word


# ---- helpers

def _down(frame):
    return frame == "image"


def _medium(frame):
    return "paper" if frame == "paper" else "screen"


def _apply(M, v):
    return [M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1]]


def _dir(deg, r=1.0):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def _rot(deg):
    c, s = _dir(deg)
    return [[c, -s], [s, c]]


def _mirror(deg):
    """The mirror in the line at `deg` degrees from the x axis towards the y axis."""
    c, s = _dir(2 * deg)
    return [[c, s], [s, -c]]


def _seen(frame, deg):
    """The angle, counted from x towards y, of the direction the eye sees `deg` degrees counter-clockwise
    from the positive x axis: the same on paper, the opposite on a screen (y down)."""
    return deg if frame == "paper" else -deg


def _towards_y(frame):
    return "counter-clockwise" if frame == "paper" else "clockwise"


def _other(sense):
    return "clockwise" if sense == "counter-clockwise" else "counter-clockwise"


def _pair(v):
    return "(" + ", ".join(str(t) for t in v) + ")"


def _letter(frame):
    """The F as it reads on this frame: on a screen its bar is at small y, which is the top."""
    return F_SHAPE if frame == "paper" else [[x, 1 - y] for x, y in F_SHAPE]


def _arc(f, r, a0, a1, color="gray", width=1.6, head=True, centre=(0, 0)):
    """`Plane.turn_arrow` from the angle a0 to a1 (degrees, from x towards y); returns its segments for `place`."""
    f.turn_arrow(centre, r, a0, a1, color, width=width, head=head)
    return f.arc_segments(centre, r, a0, a1)


def _circle(f, r=1.0, color="light"):
    """The circle of radius r about the origin, as far as the plane goes."""
    pts = [_dir(360 * k / 120, r) for k in range(121)]
    inside = [f.x0 <= x <= f.x1 and f.y0 <= y <= f.y1 for x, y in pts]
    for k in range(120):
        if inside[k] and inside[k + 1]:
            f.segment(pts[k], pts[k + 1], color, width=1.2)


def _circle_segments(r=1.0):
    return Plane.arc_segments((0, 0), r, 0, 360)


def _unit(frame, scale=78, reach=1.6, pad=20):
    """The plane around the unit circle, in the frame."""
    f = Plane(x=(-reach, reach), y=(-reach, reach), y_down=_down(frame), scale=scale, pad=pad)
    f.grid(0.5).axes()
    _circle(f)
    return f


def _arrows(f, arrows, avoid=(), dist=12):
    """Arrows from the origin [(v, colour, name)], each name placed clear of the arrows and of `avoid`."""
    lines = [((0, 0), v) for v, _, _ in arrows] + list(avoid)
    for v, colour, _ in arrows:
        f.vector(v, colour, width=2.6)
    for v, colour, name in arrows:
        if name:
            f.label(v, name, colour, **f.place(v, name, lines, dist=dist))


def _angle(f, a0, a1, r, text, avoid=(), color="gray", head=False):
    """An arc from the angle a0 to a1 at radius r, its text next to its middle."""
    pieces = _arc(f, r, a0, a1, color, width=1.4, head=head)
    half = 3.8 * len(text)  # about half the text's width, in pixels
    d = r * f.s + 10 + half    # from the vertex to the text's centre, just outside the arc
    span = abs(a1 - a0)
    if span < 60 and d * math.sin(math.radians(span / 2)) >= 8:
        # a narrow wedge with room on its bisector: the text there
        f.label(_dir((a0 + a1) / 2, d / f.s), text, color)
    elif span < 60:
        # too thin for its text: just past the end of the arc, beside the ray it ends on, outside the wedge
        past = math.degrees((half + 8) / d)
        f.label(_dir(a1 + math.copysign(past, a1 - a0), d / f.s), text, color)
    else:
        mid = _dir((a0 + a1) / 2, r)
        f.label(mid, text, color, **f.place(mid, text, list(avoid) + pieces, dist=10))
    return pieces


def _frame_plane(frame, points, room, high=26, low=11, clear=26, origin=True):
    x, y, s = fit(([(0, 0)] if origin else []) + [tuple(p) for p in points], room=room, high=high, low=low,
                  clear=clear)
    f = Plane(x, y, y_down=_down(frame), scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes()
    f.numbers(step)
    return f


# ---- the overview

def four_maps(p, lang="en"):
    """The four kinds of map of the problem, each on the letter F: before (dashed) and after."""
    # numbers no variant has: turns are 30, 60, 120, 150 degrees, mirror lines 15, 30, 60, 75
    maps = tuple(zip(WORDS[lang]["maps"], (_rot(35), _mirror(40), [[1.1, -0.55], [0.55, 1.1]],
                                           [[1, 1], [0, 1]])))  # shear factors of the variants are proper fractions
    panels = []
    for k, (name, M) in enumerate(maps):
        f = Plane(x=(-1, 1.8), y=(-0.8, 1.9), scale=56, pad=10)
        f.grid_image(M, opacity=0.25).axes()
        if k == 1:  # the mirror
            f.line((0, 0), _dir(40), "purple", width=1.6)
        f.polygon(F_SHAPE, "gray", opacity=0, width=1.2, dashed=True)
        f.polygon([_apply(M, q) for q in F_SHAPE], "purple", opacity=0.2)
        f.vector(_apply(M, (1, 0)), "blue", width=2.4).vector(_apply(M, (0, 1)), "orange", width=2.4)
        panels.append(f)
    return row(*panels, captions=[name for name, _ in maps], gap=22)


# ---- checkpoint 1: a turn

def circle_angle(p):
    """The point of the unit circle at the angle alpha, and its two coordinates."""
    f = Plane(x=(-0.5, 1.6), y=(-0.5, 1.5), scale=120, pad=20)
    f.grid(0.5).axes()
    _circle(f)
    a = 40
    P = _dir(a)
    f.segment(P, (P[0], 0), "gray", width=1.2, dashed=True)
    f.segment(P, (0, P[1]), "gray", width=1.2, dashed=True)
    f.label((P[0], 0), "cos $\\alpha$", "gray", offset=(0, 14), upright=True)
    f.label((0, P[1]), "sin $\\alpha$", "gray", offset=(-8, 0), anchor="end", upright=True)
    _arc(f, 0.3, 0, a, "gray", width=1.4, head=False)
    f.label(_dir(a / 2, 0.42), "\\alpha", "gray")
    f.vector(P, "purple", width=2.4)
    f.point(P, color="purple")
    f.label(P, "(cos $\\alpha$, sin $\\alpha$)", "purple", offset=(10, -12), anchor="start", upright=True)
    f.vector((1, 0), "blue", width=2.6).vector((0, 1), "orange", width=2.6)
    f.label((1, 0), "e_1", "blue", offset=(4, 14), anchor="start")
    f.label((0, 1), "e_2", "orange", offset=(-12, -4), anchor="end")
    return f


def example_quarter(p, lang="en"):
    """The worked example: a quarter turn counter-clockwise on paper."""
    left = _unit("paper", scale=62, reach=1.6)
    arc = _arc(left, 1.3, 15, 75)
    _arrows(left, [((1, 0), "blue", "e_1"), ((0, 1), "orange", "e_2")], arc)
    right = _unit("paper", scale=62, reach=1.6)
    right.vector((1, 0), FAINT["blue"], width=4).vector((0, 1), FAINT["orange"], width=4)
    _arrows(right, [((0, 1), "blue", "(0, 1)"), ((-1, 0), "orange", "(−1, 0)")])
    w = WORDS[lang]
    return row(left, right, between="→", gap=48, captions=[w["before"], w["quarter"]])


def your_turn(p, lang="en"):
    """The variant's frame: e_1, e_2 and the sense of the turn (not how far it goes), and the point K."""
    t = p["turn"]
    frame = t["frame"]
    left = _unit(frame, scale=74, reach=1.6)
    a0, a1 = _seen(frame, 15), _seen(frame, 75)  # the top right quarter, as the eye sees it
    if t["sense"] == "clockwise":
        a0, a1 = a1, a0
    arc = _arc(left, 1.32, a0, a1, "gray", width=1.8)
    _arrows(left, [((1, 0), "blue", "e_1"), ((0, 1), "orange", "e_2")], arc)

    K = t["point"]
    right = _frame_plane(frame, [K], room=200, high=22, low=12)
    right.point(K, color="green", r=4.5)
    right.label(K, "K", "green", **right.place(K, "K", [((0, 0), K)]))
    w = WORDS[lang]
    return row(left, right, gap=48,
               captions=[w["the_turn"].format(deg=t["deg"], sense=_say(t["sense"], lang)),
                         w["K_on"].format(medium=_say(t["medium"], lang))])


def _turned_panel(frame, t, deg):
    """e_1 and e_2 and where the turn by t (from x towards y) sends them, in a frame."""
    f = _unit(frame, scale=74, reach=1.6)
    f.vector((1, 0), FAINT["blue"], width=4).vector((0, 1), FAINT["orange"], width=4)
    r1, r2 = _dir(t), _dir(90 + t)
    f.angle((0, 0), r1, r2, "gray", radius=16)
    arc = _angle(f, 0, t, 1.3, f"{deg}°", avoid=[((0, 0), r1), ((0, 0), r2), ((0, 0), (1, 0)), ((0, 0), (0, 1))]
                 + _circle_segments(), head=True)
    _arrows(f, [(r1, "blue", "Re_1"), (r2, "orange", "Re_2")], arc + [((0, 0), (1, 0)), ((0, 0), (0, 1))])
    return f


def turned(p, lang="en"):
    """The answer R drawn twice: in the page's frame, where the turn looks as the page said, and in
    the other frame, where the same four numbers turn the other way to the eye."""
    t = p["turn"]
    other = "paper" if t["frame"] == "image" else "image"
    w = WORDS[lang]

    def say(frame, sense):  # paper or screen, which way y points, and how the turn looks there
        return {"medium": _say(_medium(frame), lang), "y": _say("up" if frame == "paper" else "down", lang),
                "sense": _say(sense, lang)}
    return row(_turned_panel(t["frame"], t["show"]["t"], t["deg"]), _turned_panel(other, t["show"]["t"], t["deg"]),
               gap=56, captions=[w["yours"].format(**say(t["frame"], t["sense"])),
                                 w["same_R"].format(**say(other, _other(t["sense"])))])


def point_rides(p):
    """K and where the turn takes it: the same distance from the origin, turned by the same angle."""
    t = p["turn"]
    K = t["point"]
    RK = _apply(_rot(t["show"]["t"]), K)
    aK = math.degrees(math.atan2(K[1], K[0]))
    path = [_dir(aK + t["show"]["t"] * k / 12, math.hypot(*K)) for k in range(13)]  # the arc stays inside
    f = _frame_plane(t["frame"], [K, RK, (-1, -1), (1, 1)] + path, room=250, high=24, low=12, clear=30)
    f.segment((0, 0), K, "light", width=1.4).segment((0, 0), RK, "light", width=1.4)
    arc = _arc(f, math.hypot(*K), aK, aK + t["show"]["t"], "gray", width=1.4)
    f.point(K, color="green", r=4.5, hollow=True)
    f.point(RK, color="green", r=4.5)
    avoid = arc + [((0, 0), K), ((0, 0), RK)]
    f.label(K, "K", "green", **f.place(K, "K", avoid))
    f.label(RK, "RK", "green", **f.place(RK, "RK", avoid))
    return f


# ---- checkpoint 2: a mirror

def mirror_rule(p, lang="en"):
    """A mirror keeps the angle between an arrow and the line, and puts the arrow on the other side."""
    f = Plane(x=(-0.3, 1.5), y=(-0.3, 1.4), scale=125, pad=16)
    f.grid(0.5).axes()
    line = 50
    f.line((0, 0), _dir(line), "purple", width=2)
    # the longer Vietnamese word sits lower on the line, where the plane has room for it on the right
    f.label(_dir(line, 1.45 if lang == "en" else 1.0), WORDS[lang]["mirror"], "purple", offset=(12, 4), anchor="start",
            upright=True)
    v, w = _dir(20), _dir(80)
    avoid = [((0, 0), v), ((0, 0), w), ((0, 0), _dir(line, 1.6))]
    a1 = _arc(f, 0.42, 20, line, "gray", width=1.4, head=False)
    a2 = _arc(f, 0.42, line, 80, "gray", width=1.4, head=False)
    f.label(_dir(35, 0.56), "30°", "gray").label(_dir(65, 0.56), "30°", "gray")
    _arrows(f, [(v, "green", "v"), (w, "green", "v'")], avoid + a1 + a2)
    return f


def _line_through(f, deg, color="purple"):
    f.line((0, 0), _dir(deg), color, width=2)
    reach = 2 * max(abs(f.x0), abs(f.x1), abs(f.y0), abs(f.y1))
    return [(_dir(deg, -reach), _dir(deg, reach))]


def your_mirror(p, lang="en"):
    """The variant's frame: the mirror line, e_1 and e_2, the angle the page gives; and the point Q."""
    m = p["mirror"]
    frame, s = m["frame"], m["show"]["s"]
    left = _unit(frame, scale=92, reach=1.4)
    line = _line_through(left, s)
    arc = _angle(left, 0, s, 0.55, f"{m['deg']}°", line + [((0, 0), (1.4, 0))])
    _arrows(left, [((1, 0), "blue", "e_1"), ((0, 1), "orange", "e_2")], line + arc)

    Q = m["point"]
    right = _frame_plane(frame, [Q], room=200, high=22, low=12)
    line = _line_through(right, s)
    right.point(Q, color="green", r=4.5)
    right.label(Q, "Q", "green", **right.place(Q, "Q", line))
    w = WORDS[lang]
    return row(left, right, gap=48,
               captions=[w["mirror_line"].format(slope=_say(m["slope"], lang), deg=m["deg"]),
                         w["Q_on"].format(medium=_say(m["medium"], lang))])


def mirrored(p):
    """Where the mirror sends e_1 and e_2: each the same angle from the line, on its other side."""
    m = p["mirror"]
    frame, s = m["frame"], m["show"]["s"]
    f = _unit(frame, scale=110, reach=1.4)
    line = _line_through(f, s)
    f.vector((1, 0), FAINT["blue"], width=4).vector((0, 1), FAINT["orange"], width=4)
    m1, m2 = _dir(2 * s), _dir(2 * s - 90)
    avoid = line + [((0, 0), m1), ((0, 0), m2), ((0, 0), (1, 0)), ((0, 0), (0, 1))]
    a1 = _angle(f, 0, s, 0.5, f"{m['deg']}°", avoid)
    a2 = _angle(f, s, 2 * s, 0.5, f"{m['deg']}°", avoid + a1)
    _arrows(f, [(m1, "blue", "Me_1"), (m2, "orange", "Me_2")], avoid + a1 + a2)
    return f


def _letter_panel(frame, M, names, line=None):
    f = _unit(frame, scale=80, reach=1.6)
    f.grid_image(M, step=0.5, opacity=0.2)
    lines = _line_through(f, line) if line is not None else []
    f.polygon(_letter(frame), "gray", opacity=0, width=1.2, dashed=True)
    shape = [_apply(M, q) for q in _letter(frame)]
    f.polygon(shape, "purple", opacity=0.22)
    c1, c2 = _apply(M, (1, 0)), _apply(M, (0, 1))
    edges = [(a, b) for F in (shape, _letter(frame)) for a, b in zip(F, F[1:] + F[:1])]
    _arrows(f, [(c1, "blue", names[0]), (c2, "orange", names[1])], edges + lines, dist=16)
    return f


def mirror_vs_turn(p, lang="en"):
    """The turn by 2 phi and the mirror: e_1 lands on the same place, e_2 on opposite places, and the
    letter F reads backwards after the mirror only."""
    m = p["mirror"]
    frame, s = m["frame"], m["show"]["s"]
    return row(_letter_panel(frame, _rot(2 * s), ("Te_1", "Te_2")),
               _letter_panel(frame, _mirror(s), ("Me_1", "Me_2"), line=s), gap=48,
               captions=[WORDS[lang]["turn_T"], WORDS[lang]["your_M"]])


def point_mirrored(p):
    """Q and its mirror image: straight across the line, as far behind it as Q is in front."""
    m = p["mirror"]
    s, Q = m["show"]["s"], m["point"]
    MQ = _apply(_mirror(s), Q)
    f = _frame_plane(m["frame"], [Q, MQ], room=280, high=50, low=12, clear=30)
    if math.dist(Q, MQ) * f.s < 40:  # Q near the line: the two points only, close up (the line still crosses)
        f = _frame_plane(m["frame"], [Q, MQ], room=220, high=90, low=12, clear=40, origin=False)
    line = _line_through(f, s)
    d = _dir(s)
    along = Q[0] * d[0] + Q[1] * d[1]
    foot = (along * d[0], along * d[1])
    f.segment(Q, MQ, "gray", width=1.4, dashed=True)
    if math.dist(Q, foot) * f.s > 30:  # the right-angle mark, unless it would sit on Q
        f.angle(foot, Q, (foot[0] + d[0], foot[1] + d[1]), "gray", radius=12)
    f.point(Q, color="green", r=4.5, hollow=True)
    f.point(MQ, color="green", r=4.5)
    avoid = line + [(Q, MQ)]
    f.label(Q, "Q", "green", **f.place(Q, "Q", avoid))
    f.label(MQ, "MQ", "green", **f.place(MQ, "MQ", avoid))
    return f


def flip_widget(p, lang="en"):
    """The variant's M as a map to hold, with the letter F on it."""
    m = p["mirror"]
    M = _mirror(m["show"]["s"])
    entries = [[round(v, 4) + 0.0 for v in r] for r in M]
    fallback = _letter_panel(m["frame"], M, ("Me_1", "Me_2"))
    return Widget("linear-map", {"matrix": entries, "range": 2, "snap": 0.5, "y_down": _down(m["frame"]),
                                 "shape": _letter(m["frame"]), "names": ["Me_1", "Me_2"], "readout": ["matrix"]},
                  fallback, lang)


# ---- checkpoint 3: reading a matrix

def _columns_panel(r, name, frame, lim, scale):
    f = Plane((-lim, lim), (-lim, lim), y_down=_down(frame), scale=scale, pad=24)
    step = tick_step(scale)
    f.grid(step).axes()
    f.numbers(step)
    M = r[name]
    c1, c2 = [M[0][0], M[1][0]], [M[0][1], M[1][1]]
    return f, c1, c2


def _lim(r):
    return max(abs(v) for name in "AB" for row_ in r[name] for v in row_) + 1


def _sense_icon(frame, sense):
    f = Plane(x=(-2.4, 2.4), y=(-1.4, 1.4), y_down=_down(frame), scale=36, pad=14)  # wide for its caption
    f.axes()
    a0, a1 = _seen(frame, 20), _seen(frame, 320)
    if sense == "clockwise":
        a0, a1 = a1, a0
    _arc(f, 0.85, a0, a1, "gray", width=1.8)
    f.label(_dir(_seen(frame, 45), 0.42), "+", "ink")
    return f


def your_matrices(p, lang="en"):
    """The columns of A and of B as arrows, in the page's frame, and the sense the page calls positive."""
    r = p["read"]
    lim = _lim(r)
    scale = min(22, 200 / (2 * lim))
    panels = []
    for name in "AB":
        f, c1, c2 = _columns_panel(r, name, r["frame"], lim, scale)
        _arrows(f, [(c1, "blue", f"{name}e_1"), (c2, "orange", f"{name}e_2")])
        panels.append(f)
    return row(*panels, _sense_icon(r["frame"], r["sense"]), gap=36,
               captions=[WORDS[lang]["columns"].format(name=name) for name in "AB"]
               + [WORDS[lang]["positive"].format(sense=_say(r["sense"], lang))])


def _root_text(n):
    k = max(d for d in range(1, math.isqrt(n) + 1) if n % (d * d) == 0)
    rest = n // (k * k)
    return str(k) if rest == 1 else ("" if k == 1 else str(k)) + "√" + str(rest)


def square_grows(p, lang="en"):
    """The unit square, and the square of A's two columns: as long as A's scale, turned."""
    r = p["read"]
    a, b = r["show"]["A"]["a"], r["show"]["A"]["b"]
    c1, c2 = (a, b), (-b, a)
    corner = (a - b, a + b)
    left = _unit(r["frame"], scale=48, reach=1.9)
    left.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], "blue", opacity=0.14, stroke=False)
    _arrows(left, [((1, 0), "blue", "e_1"), ((0, 1), "orange", "e_2")])
    right = _frame_plane(r["frame"], [c1, c2, corner], room=250, high=22, low=10, clear=24)
    right.polygon([(0, 0), c1, corner, c2], "blue", opacity=0.14, stroke=False)
    side = _root_text(a * a + b * b)
    right.segment(c1, corner, "light", width=1.2).segment(c2, corner, "light", width=1.2)
    mid = (a / 2, b / 2)
    edges = [((0, 0), c1), ((0, 0), c2), (c1, corner), (c2, corner)]
    right.label(mid, side, "gray", **right.place(mid, side, edges + [((0, 0), corner)], dist=10))
    _arrows(right, [(c1, "blue", "Ae_1"), (c2, "orange", "Ae_2")], edges)
    return row(left, right, between="→", gap=48, captions=[WORDS[lang]["side_1"], WORDS[lang]["side"].format(side=side, area=a * a + b * b)])


def atan_trap(p):
    """The matrix with a < 0: its first column, and the opposite arrow, where arctan(b/a) points."""
    r = p["read"]
    X = r["show"]["back"]
    d = r["show"][X]
    a, b = d["a"], d["b"]
    true, atan = float(d["towards_y"]), float(d["atan"])
    lim = max(abs(a), abs(b)) + 1
    f = Plane((-lim, lim), (-lim, lim), y_down=_down(r["frame"]), scale=min(46, 260 / (2 * lim)), pad=24)
    step = tick_step(f.s)
    f.grid(step).axes()
    f.numbers(step)
    lines = [((0, 0), (a, b)), ((0, 0), (-a, -b))]
    f.arrow((0, 0), (-a, -b), "red", width=2.2, dashed=True)
    f.vector((a, b), "blue", width=2.6)
    r_true, r_atan = 40 / f.s, 24 / f.s
    arcs = f.arc_segments((0, 0), r_true, 0, true) + f.arc_segments((0, 0), r_atan, 0, atan)
    arcs += _angle(f, 0, true, r_true, f"{true:.1f}°", lines + arcs, "blue")
    arcs += _angle(f, 0, atan, r_atan, f"{atan:.1f}°", lines + arcs, "red")
    f.label((a, b), f"{X}e_1", "blue", **f.place((a, b), f"{X}e_1", lines + arcs))
    f.label((-a, -b), "arctan", "red", **f.place((-a, -b), "arctan", lines + arcs))
    return f


def read_both(p, lang="en"):
    """The angles of A and B as the page counts them: from the x axis to the first column."""
    r = p["read"]
    lim = _lim(r)
    scale = min(22, 200 / (2 * lim))
    panels = []
    for name in "AB":
        f, c1, c2 = _columns_panel(r, name, r["frame"], lim, scale)
        towards = float(r["show"][name]["towards_y"])
        shown = float(r["show"][name]["angle"])
        rad = 30 / scale
        lines = [((0, 0), c1), ((0, 0), c2)] + f.arc_segments((0, 0), rad, 0, towards)
        arc = _angle(f, 0, towards, rad, f"{shown:.1f}°", lines)
        _arrows(f, [(c1, "blue", f"{name}e_1"), (c2, "orange", f"{name}e_2")], arc)
        panels.append(f)
    return row(*panels, _sense_icon(r["frame"], r["sense"]), gap=36,
               captions=["$A$", "$B$", WORDS[lang]["positive"].format(sense=_say(r["sense"], lang))])


# ---- checkpoint 4: a slant

def shear_cards(p, lang="en"):
    """A shear on a pack of cards with the factor k = 1, which no variant has (theirs are proper fractions):
    every card slides by k times its distance from the axis."""
    axis = p["slant"]["axis"] if p else "x"
    k = 1

    def flip(q):  # the shear along y is the one along x with x and y exchanged
        return q if axis == "x" else (q[1], q[0])

    panels = []
    for kk in (0, k):
        wide, tall = (-0.6, 6.6), (-0.6, 3.8)
        f = Plane(x=wide if axis == "x" else tall, y=tall if axis == "x" else wide, scale=32, pad=14)
        f.grid().axes()
        for i in range(3):
            card = [(kk * i, i), (3 + kk * i, i), (3 + kk * (i + 1), i + 1), (kk * (i + 1), i + 1)]
            f.polygon([flip(q) for q in card], "purple", opacity=0.1 + 0.06 * i, width=1.4)
        if kk:
            for h in (1, 2, 3):
                f.arrow(flip((0, h)), flip((kk * h, h)), "green", width=2.2)
                # how far the card slides, beside the middle of its arrow
                f.label(flip((kk * h / 2, h)), f"+{kk * h}", "green",
                        offset=(0, -10) if axis == "x" else (-14, 0))
        panels.append(f)
    w = WORDS[lang]
    return row(*panels, between="→", gap=48, captions=[w["before"], w["after_shear_k"].format(axis=axis)])


def _writing(sl, S=None):
    """The writing of the page as segments: for a shear along x a letter N whose two upright strokes are
    parallel to the stroke from the origin to T; along y three upright strokes standing on the baseline
    from the origin to T. With S, carried through it."""
    T = sl["tip"]
    up = 1 if sl["frame"] == "paper" else -1
    if sl["axis"] == "x":
        w = max(2, round(0.5 * abs(T[1])))
        segs = [((0, 0), tuple(T)), (tuple(T), (w, 0)), ((w, 0), (w + T[0], T[1]))]
    else:
        h = max(2, round(0.35 * T[0]))
        segs = [((0, 0), tuple(T))]
        for t in (0.25, 0.55, 0.85):
            base = (t * T[0], t * T[1])
            segs.append((base, (base[0], base[1] + up * h)))
    if S:
        segs = [(tuple(_apply(S, a)), tuple(_apply(S, b))) for a, b in segs]
    return segs


def _shear(sl):
    T = sl["tip"]
    if sl["axis"] == "x":
        return [[1, -T[0] / T[1]], [0, 1]]
    return [[1, 0], [-T[1] / T[0], 1]]


def your_stroke(p):
    """The variant's frame: the slanted stroke (or the sloping baseline) from the origin to T, and Q."""
    sl = p["slant"]
    T, Q = sl["tip"], sl["point"]
    segs = _writing(sl)
    shown = segs[:1] if sl["axis"] == "x" else segs
    f = _frame_plane(sl["frame"], [T, Q] + [b for _, b in shown], room=270, high=48, low=12, clear=28)
    for k, (a, b) in enumerate(shown):
        f.segment(a, b, "purple" if k == 0 else "gray", width=4 if k == 0 else 2.6)
    f.point(T, color="purple", r=4.5)
    f.point(Q, color="green", r=4.5)
    f.label(T, "T", "purple", **f.place(T, "T", shown))
    f.label(Q, "Q", "green", **f.place(Q, "Q", shown))
    return f


def basis_slides(p):
    """Where the shear sends e_1 and e_2: one stays on the axis the shear leaves alone, one slides."""
    sl = p["slant"]
    S = _shear(sl)
    f = _unit(sl["frame"], scale=64, reach=2.2)
    c1, c2 = _apply(S, (1, 0)), _apply(S, (0, 1))
    square = [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))]
    f.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], "gray", opacity=0, width=1.2, dashed=True)
    f.polygon([(0, 0), c1, (c1[0] + c2[0], c1[1] + c2[1]), c2], "blue", opacity=0.14, stroke=False)
    moved = (0, 1) if sl["axis"] == "x" else (1, 0)
    landed = c2 if sl["axis"] == "x" else c1
    f.vector(moved, FAINT["orange" if sl["axis"] == "x" else "blue"], width=4)
    f.arrow(moved, landed, "gray", width=1.6)
    slide = [(moved, landed)] + square
    k = "k = " + _k_text(sl)
    mid = ((moved[0] + landed[0]) / 2, (moved[1] + landed[1]) / 2)
    f.label(mid, k, "gray", **f.place(mid, k, slide + [((0, 0), c1), ((0, 0), c2)], dist=10))
    _arrows(f, [(c1, "blue", "Se_1"), (c2, "orange", "Se_2")], slide)
    return f


def _k_text(sl):
    T = sl["tip"]
    num, den = (-T[0], T[1]) if sl["axis"] == "x" else (-T[1], T[0])
    g = math.gcd(num, den)
    num, den = num // g, den // g
    if den < 0:
        num, den = -num, -den
    return ("−" if num < 0 else "") + f"{abs(num)}/{den}"


def _writing_panel(sl, segs, points, frame_points, room=250):
    f = _frame_plane(sl["frame"], frame_points, room=room, high=46, low=9, clear=28)
    for a, b in segs:
        f.segment(a, b, "purple", width=3.4)
    labels = []
    for at, name, colour, hollow in points:
        f.point(at, color=colour, r=5.5 if hollow else 4.5, hollow=hollow)  # a hollow Q stays visible on a stroke
        labels.append((at, name, colour))
    for at, name, colour in labels:
        f.label(at, name, colour, **f.place(at, name, segs))
    return f


def deskew(p, lang="en"):
    """The writing and Q before the shear, and after it: the stroke upright (or the baseline level)."""
    sl = p["slant"]
    S = _shear(sl)
    T, Q = sl["tip"], sl["point"]
    ST, SQ = _apply(S, T), _apply(S, Q)
    before, after = _writing(sl), _writing(sl, S)
    every = [q for seg in before + after for q in seg] + [Q, SQ]
    return row(_writing_panel(sl, before, [(T, "T", "purple", False), (Q, "Q", "green", True)], every),
               _writing_panel(sl, after, [(ST, "ST", "purple", False), (SQ, "SQ", "green", False)], every),
               between="→", gap=44, captions=[WORDS[lang]["before"], WORDS[lang]["after_S"]])


def shear_or_turn(p, lang="en"):
    """The same writing sheared and turned: both set the stroke straight, only the shear keeps the rest.
    Along x the baseline of the letter is drawn in gray: the shear keeps it level, the turn tilts it."""
    sl = p["slant"]
    T = sl["tip"]
    target = (0, T[1]) if sl["axis"] == "x" else (T[0], 0)
    turn = math.degrees(math.atan2(target[1], target[0]) - math.atan2(T[1], T[0]))
    panels, every, drawn = [], [], []
    for M in (_shear(sl), _rot(turn)):
        segs = _writing(sl, M)
        if sl["axis"] == "x":
            w = _writing(sl)[1][1][0]  # the foot of the N's second stroke
            base = (tuple(_apply(M, (-1, 0))), tuple(_apply(M, (w + 1, 0))))
        else:
            base = None
        drawn.append((segs, base))
        every += [q for seg in segs + ([base] if base else []) for q in seg]
    for segs, base in drawn:
        f = _frame_plane(sl["frame"], every, room=220, high=22, low=9, clear=16)
        if base:
            f.segment(base[0], base[1], "purple", width=2, dashed=True)
        for a, b in segs:
            f.segment(a, b, "purple", width=3.4)
        panels.append(f)
    return row(*panels, gap=48, captions=[WORDS[lang]["shear"], WORDS[lang]["turn"]])


def deskew_widget(p, lang="en"):
    """The variant's shear as a map to hold, on one slanted bar of the writing, scaled to the widget."""
    sl = p["slant"]
    T = sl["tip"]
    S = _shear(sl)
    up = 1 if sl["frame"] == "paper" else -1
    if sl["axis"] == "x":
        u = (1.5 * T[0] / abs(T[1]), 1.5 * T[1] / abs(T[1]))
        bar = [(0, 0), (0.25, 0), (0.25 + u[0], u[1]), (u[0], u[1])]
    else:
        u = (1.5, 1.5 * T[1] / T[0])
        bar = [(0, 0), u, (u[0], u[1] + 0.25 * up), (0, 0.25 * up)]
    bar = [[round(x, 4), round(y, 4)] for x, y in bar]
    entries = [[round(v, 4) + 0.0 for v in r] for r in S]
    f = _unit(sl["frame"], scale=85, reach=2)
    f.grid_image(S, step=0.5, opacity=0.2)
    f.polygon([_apply(S, q) for q in bar], "purple", opacity=0.22)
    _arrows(f, [(_apply(S, (1, 0)), "blue", "Se_1"), (_apply(S, (0, 1)), "orange", "Se_2")])
    return Widget("linear-map", {"matrix": entries, "range": 2, "snap": 0.1, "y_down": _down(sl["frame"]),
                                 "shape": bar, "names": ["Se_1", "Se_2"], "readout": ["matrix"]}, f, lang)


# ---- words the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    t = p["turn"]
    if lang != "vi":
        return {"words": {"turn_other_medium": "a screen" if t["frame"] == "paper" else "paper",
                          "turn_other_sense": _other(t["sense"])}}
    # the Vietnamese pages take every English word of the variant from here
    words = {"turn_other_medium": VI[_medium("image" if t["frame"] == "paper" else "paper")],
             "turn_other_sense": VI[_other(t["sense"])]}
    for part in ("turn", "mirror", "read", "slant"):
        for key in ("sense", "other_sense", "medium", "y", "slope"):
            if key in p[part]:
                words[f"{part}_{key}"] = VI[p[part][key]]
    words["read_towards_y"] = VI[_towards_y(p["read"]["frame"])]
    return {"words": words}
