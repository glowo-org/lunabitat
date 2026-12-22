"""Figures of rotate-about-centre (D-020).

One colour for one role on every page: blue is e_1 and where a map sends it (a first column), orange
e_2 and where it lands; purple is a shape that the maps carry (the letter F, the image, the card in
space); green is a point that is carried along (K, the centre c, the point X) and where it lands; gray
marks guides (axes, the arrow of a shift or of a step, arcs that show a turn); red is what the wrong
order gives. Dashed gray is a shape where it was before a step. In space, the translation of the motion
that acts first is blue, the one of the motion that acts last orange, and their sum green.

Checkpoint 1 is drawn on squared paper (y up), checkpoint 2 in an image (`y_down=True`, the origin in
the top-left corner). Briefs draw the givens only: each step on its own, the image and its centre, the
two motions. The pipelines, the turn about the centre, the product of the motions and the places of the
point are drawn on the after pages. The examples of the overview and of checkpoint 2's brief turn by 30
degrees, which no variant does.
"""
import math

from draw import Plane, Space, fit, row, tick_step

# a letter F inside the unit square, as it looks on paper (y up); it shows a turn and a flip
F_SHAPE = [[0.2, 0.1], [0.2, 0.9], [0.8, 0.9], [0.8, 0.7], [0.4, 0.7], [0.4, 0.58], [0.7, 0.58], [0.7, 0.4],
           [0.4, 0.4], [0.4, 0.1]]
SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]
I2 = [[1, 0], [0, 1]]
I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
FAINT = {"blue": "#a9c1f5"}
EX, EY, EZ = (1, 0, 0), (0, 1, 0), (0, 0, 1)
# a square card standing in the plane x = 0, with an F printed on it facing +x: a turn of space shows on it
CARD_SIZE = 2.5
CARD = [(0, 0, 0), (0, CARD_SIZE, 0), (0, CARD_SIZE, CARD_SIZE), (0, 0, CARD_SIZE)]
CARD_F = [(0, CARD_SIZE * x, CARD_SIZE * y) for x, y in F_SHAPE]

# the words drawn in the figures, by page language (D-021); maths labels stay as they are
WORDS = {
    "en": {"start": "start", "stretch_turn": "stretch, then turn", "turn_stretch": "turn, then stretch",
           "stretch_S": "the stretch $S$", "rotation_R": "the rotation $R$", "keypoint": "the keypoint $K$",
           "first": "first ${name}$", "then": "then ${name}$: ${product}$",
           "shift_minus": "1. shift by $-c$", "turn_R": "2. turn with $R$",
           "shift_plus": "3. shift back by $+c$", "your_image": "your image, $y$ down", "the_turn": "the turn $R$",
           "stays": "the centre stays", "about_minus": "a turn about $-c$",
           "motion": "the motion ${name}$"},
    "vi": {"start": "ban đầu", "stretch_turn": "kéo giãn rồi quay", "turn_stretch": "quay rồi kéo giãn",
           "stretch_S": "phép kéo giãn $S$", "rotation_R": "phép quay $R$", "keypoint": "điểm mốc $K$",
           "first": "trước tiên ${name}$", "then": "sau đó ${name}$: ${product}$",
           "shift_minus": "1. dịch một đoạn $-c$", "turn_R": "2. quay bằng $R$",
           "shift_plus": "3. dịch lại một đoạn $+c$", "your_image": "ảnh của bạn, $y$ hướng xuống",
           "the_turn": "phép quay $R$", "stays": "tâm đứng yên", "about_minus": "phép quay quanh $-c$",
           "motion": "phép dời hình ${name}$"},
}
# the words of the variant that the Vietnamese pages need (`show`)
VI = {"stretch": "phép kéo giãn", "rotation": "phép quay"}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- helpers

def _apply(M, v):
    return tuple(sum(float(m) * float(t) for m, t in zip(r, v)) for r in M)


def _mul(A, B):
    return [[sum(float(a) * float(b) for a, b in zip(r, col)) for col in zip(*B)] for r in A]


def _rot(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[c, -s], [s, c]]


def _rotation(d):
    """The rotation of a part of the variant, from its three integers."""
    c, s = d["cn"] / d["den"], d["sn"] / d["den"]
    return [[c, -s], [s, c]]


def _deg(R):
    """The angle the rotation adds, counted from the x axis towards the y axis."""
    return math.degrees(math.atan2(R[1][0], R[0][0]))


def _plane(points, room, y_down=False, high=40, low=1, clear=24, numbers=True, pad=24):
    """A plane around the origin and the points, with its grid, axes and numbers."""
    x, y, s = fit([(0, 0)] + [tuple(q) for q in points], room=room, high=high, low=low, clear=clear)
    f = Plane(x, y, y_down=y_down, scale=s, pad=pad)
    step = tick_step(s)
    f.grid(step).axes()
    if numbers:
        f.numbers(step)
    return f


def _shape(f, M, before=None, names=None):
    """The unit square and the letter F carried by the 2x2 matrix M, with M's columns as arrows;
    `before`, a matrix, draws them dashed where they were."""
    if before is not None:
        f.polygon([_apply(before, q) for q in SQUARE], "gray", opacity=0, width=1.1, dashed=True)
        f.polygon([_apply(before, q) for q in F_SHAPE], "gray", opacity=0, width=1.1, dashed=True)
    f.polygon([_apply(M, q) for q in SQUARE], "blue", opacity=0.10, stroke=False)
    f.polygon([_apply(M, q) for q in F_SHAPE], "purple", opacity=0.25)
    c1, c2 = _apply(M, (1, 0)), _apply(M, (0, 1))
    f.vector(c1, "blue", width=2.4).vector(c2, "orange", width=2.4)
    if names:
        edges = [((0, 0), c1), ((0, 0), c2), (c1, (c1[0] + c2[0], c1[1] + c2[1])), (c2, (c1[0] + c2[0], c1[1] + c2[1]))]
        if before is not None:  # the dashed square and F as well
            for shape in (SQUARE, F_SHAPE):
                q = [_apply(before, v) for v in shape]
                edges += list(zip(q, q[1:] + q[:1]))
        for v, colour, name in ((c1, "blue", names[0]), (c2, "orange", names[1])):
            f.label(v, name, colour, **f.place(v, name, edges, dist=11))


def _points_labels(f, points, avoid, axes=None, inside=()):
    """Points [(at, name, colour, hollow)], drawn, then named clear of `avoid` and of each other
    (a point with no name is drawn only)."""
    for at, _, colour, hollow in points:
        f.point(at, color=colour, r=4.5, hollow=hollow)
    others = [at for at, _, _, _ in points]
    for at, name, colour, _ in points:
        if name:
            f.label(at, name, colour, **f.place(at, name, list(avoid) + [q for q in others if q != at], dist=9, axes=axes,
                                                inside=inside))


# ---- the overview

def two_orders(p, lang="en"):
    """A stretch and a 30-degree turn (no variant's numbers) in the two orders, on the letter F."""
    S0, R0 = [[1.8, 0], [0, 0.6]], _rot(30)
    panels = []
    for M in (I2, _mul(R0, S0), _mul(S0, R0)):
        f = Plane(x=(-1.2, 2.1), y=(-0.5, 1.8), scale=54, pad=10)
        f.grid_image(M, step=0.5, opacity=0.25).axes()
        _shape(f, M, before=None if M is I2 else I2)
        panels.append(f)
    w = _w(lang)
    return row(*panels, gap=34, captions=[w["start"], w["stretch_turn"], w["turn_stretch"]])


# ---- checkpoint 1: two pipelines

def two_steps(p, lang="en"):
    """Each step alone on the unit square and the F (S's and R's columns are given), and the point K."""
    t = p["two"]
    S, R, K = t["S"], _rotation(t), t["K"]
    left = _plane([(t["a"], t["b"]), (1, 1), (-1, -1)], room=180, high=36, clear=22)
    _shape(left, S, before=I2, names=("Se_1", "Se_2"))
    mid = Plane((-1.6, 1.6), (-1.6, 1.6), scale=58, pad=22)
    mid.grid(0.5).axes()
    _shape(mid, R, before=I2, names=("Re_1", "Re_2"))
    right = _plane([K, (-1, -1), (1, 1)], room=180, high=26, clear=24)
    _points_labels(right, [(tuple(K), "K", "green", False)], [])
    w = _w(lang)
    return row(left, mid, right, gap=38, captions=[w["stretch_S"], w["rotation_R"], w["keypoint"]])


def _pipeline(p, k, lang):
    t = p["two"]
    S, R = t["S"], _rotation(t)
    first = t["first"] if k == 1 else ("rotation" if t["first"] == "stretch" else "stretch")
    (A, a), (B, b) = ((S, "S"), (R, "R")) if first == "stretch" else ((R, "R"), (S, "S"))
    # one frame for both pipelines, so that the two strips compare
    every = [_apply(M, q) for M in (I2, S, R, _mul(R, S), _mul(S, R)) for q in SQUARE]
    x, y, s = fit(every, room=280, high=48, low=6, clear=10)
    panels = []
    for M, before in ((A, I2), (_mul(B, A), A)):
        f = Plane(x, y, scale=s, pad=12)
        f.grid(tick_step(s)).axes()
        _shape(f, M, before)
        panels.append(f)
    w = _w(lang)
    return row(*panels, between="→", gap=40,
               captions=[w["first"].format(name=a), w["then"].format(name=b, product=f"{b}{a}")])


def pipeline_1(p, lang="en"):
    """Pipeline 1 on the unit square and the F, step by step (the columns of M_1 at the end)."""
    return _pipeline(p, 1, lang)


def pipeline_2(p, lang="en"):
    """Pipeline 2, in the same frame as pipeline 1."""
    return _pipeline(p, 2, lang)


# ---- checkpoint 2: a turn about the centre

def _image(W, H):
    """The image from (0, 0) to (W, H) on a screen, and an F filling it as it reads there."""
    return [(0, 0), (W, 0), (W, H), (0, H)], [(x * W, (1 - y) * H) for x, y in F_SHAPE]


def _draw_image(f, g, W, H, style="solid"):
    """The image moved by g (a function of a point): "before" dashed gray, "solid" purple, "wrong" red.
    Returns the edges of its frame and its F, for `place`."""
    rect, letter = _image(W, H)
    rect, letter = [g(q) for q in rect], [g(q) for q in letter]
    if style == "before":
        f.polygon(rect, "gray", opacity=0, width=1.1, dashed=True)
        f.polygon(letter, "gray", opacity=0, width=1.1, dashed=True)
    else:
        colour = {"solid": "purple", "wrong": "red"}[style]
        f.polygon(rect, colour, opacity=0.08, width=1.4)
        f.polygon(letter, colour, opacity=0.3, width=1.2)
    return [e for shape in (rect, letter) for e in zip(shape, shape[1:] + shape[:1])]


def _affine(R, c_before, c_after):
    """q -> R (q + c_before) + c_after."""
    def g(q):
        x, y = q[0] + c_before[0], q[1] + c_before[1]
        return (R[0][0] * x + R[0][1] * y + c_after[0], R[1][0] * x + R[1][1] * y + c_after[1])
    return g


def _turn_mark(f, centre, R, radius):
    """A curved arrow about `centre` that turns as R does, and its segments for `place`."""
    a = _deg(R)
    start = -45 - a / 2 if abs(a) < 170 else -90  # around the middle of the image's lower right
    f.turn_arrow(centre, radius, start, start + a, "gray", width=1.6)
    return f.arc_segments(centre, radius, start, start + a)


def _strip(W, H, R, lang, room=190):
    """The three steps of a turn about the centre of the image W x H: shift, turn, shift back."""
    c = (W / 2, H / 2)
    stages = [_affine(I2, (0, 0), (0, 0)), _affine(I2, (-c[0], -c[1]), (0, 0)),
              _affine(R, (-c[0], -c[1]), (0, 0)), _affine(R, (-c[0], -c[1]), c)]
    every = [g(q) for g in stages for q in _image(W, H)[0]] + [(0, 0)]
    x, y, s = fit(every, room=room, high=30, low=0.5, clear=14)
    panels = []
    for k in (1, 2, 3):
        f = Plane(x, y, y_down=True, scale=s, pad=14)
        f.grid(tick_step(s)).axes()
        edges = _draw_image(f, stages[k - 1], W, H, "before") + _draw_image(f, stages[k], W, H, "solid")
        if k == 1:
            f.arrow(c, (0, 0), "gray", width=1.6)
            _points_labels(f, [(c, "c", "green", True), ((0, 0), "", "green", False)], edges + [(c, (0, 0))])
        elif k == 2:
            arc = _turn_mark(f, (0, 0), R, 0.55 * min(c))
            _points_labels(f, [((0, 0), "", "green", False)], edges + arc)
        else:
            f.arrow((0, 0), c, "gray", width=1.6)
            _points_labels(f, [(c, "c", "green", False)], edges + [(c, (0, 0))])
        panels.append(f)
    w = _w(lang)
    return row(*panels, between="→", gap=36, captions=[w["shift_minus"], w["turn_R"], w["shift_plus"]])


EXAMPLE_IMAGE = (8, 6)  # the image of the brief's example, turned by 30 degrees


def three_steps(p, lang="en"):
    """The example image, 8 x 6, turned by 30 degrees about its centre (4, 3) in three steps."""
    return _strip(*EXAMPLE_IMAGE, _rot(30), lang)


def your_image(p, lang="en"):
    """The variant's image (the origin in its top-left corner, its centre c) and the turn R's columns."""
    a = p["about"]
    c = tuple(a["c"])
    W, H = 2 * c[0], 2 * c[1]
    R = _rotation(a)
    left = _plane([(W, H)], room=220, y_down=True, high=30, clear=20)
    edges = _draw_image(left, _affine(I2, (0, 0), (0, 0)), W, H, "solid")
    _points_labels(left, [(c, "c", "green", False)], edges)
    right = Plane((-1.6, 1.6), (-1.6, 1.6), y_down=True, scale=58, pad=22)
    right.grid(0.5).axes()
    _shape(right, R, before=I2, names=("Re_1", "Re_2"))
    w = _w(lang)
    return row(left, right, gap=40, captions=[w["your_image"], w["the_turn"]])


def two_products(p, lang="en"):
    """M = T(c) R T(-c) keeps the centre; T(-c) R T(c) turns about -c and moves the image away."""
    a = p["about"]
    c = tuple(a["c"])
    W, H = 2 * c[0], 2 * c[1]
    R = _rotation(a)
    rect0 = _image(W, H)[0]
    good, bad = _affine(R, (-c[0], -c[1]), c), _affine(R, c, (-c[0], -c[1]))
    panels = []
    for g, centre, style in ((good, c, "solid"), (bad, (-c[0], -c[1]), "wrong")):
        moved = g(c)
        f = _plane(rect0 + [g(q) for q in rect0] + [centre], room=240 if style == "solid" else 300, y_down=True,
                   high=30, clear=22)
        edges = _draw_image(f, _affine(I2, (0, 0), (0, 0)), W, H, "before") + _draw_image(f, g, W, H, style)
        arc = _turn_mark(f, centre, R, 0.4 * min(c))
        if style == "solid":
            _points_labels(f, [(c, "c", "green", False)], edges + arc)
        else:
            card = [g(q) for q in rect0]
            _points_labels(f, [(centre, "-c", "red", False), (c, "c", "green", True), (moved, "", "green", False)],
                           edges + arc, inside=[card])
            # the point's name outside the card: away from -c, and never towards the image where it was
            above = moved[1] < centre[1] or moved[0] > 0
            edge = (min if above else max)(q[1] for q in card)
            f.label((moved[0], edge), "2Rc-c", "green", offset=(0, -12 if above else 12))
        panels.append(f)
    w = _w(lang)
    return row(*panels, gap=40, captions=["$T(c)\\,R\\,T(-c)$: " + w["stays"], "$T(-c)\\,R\\,T(c)$: " + w["about_minus"]])


# ---- checkpoints 3 and 4: two motions of space

def _blocks(M):
    """The rotation block and the translation of a motion given as a 4x4 matrix (a given of the page)."""
    return [r[:3] for r in M[:3]], [r[3] for r in M[:3]]


def _move(R, t=(0, 0, 0)):
    return lambda q: tuple(a + float(b) for a, b in zip(_apply(R, q), t))


def _space(points, view, room, high=60.0, margin=0.8, pad=24):
    """Space around the origin and the points, seen from `view`, about `room` pixels at its widest, the
    frame cut to what is drawn: the points and the axes."""
    lo = [min([0.0] + [float(q[k]) for q in points]) - margin for k in range(3)]
    # each axis reaches 2 units on its positive side, so that its arrow and name stay clear of the origin
    hi = [max(2.0, max([0.0] + [float(q[k]) for q in points]) + margin) for k in range(3)]
    ends = [tuple(v if j == k else 0 for j in range(3)) for k in range(3) for v in (lo[k], hi[k])]
    kw = dict(x=(lo[0], hi[0]), y=(lo[1], hi[1]), z=(lo[2], hi[2]), turn=view[0], tilt=view[1], fit=[*points, *ends])
    probe = Space(**kw, scale=1, pad=0)
    return Space(**kw, scale=min(high, room / max(probe.width, probe.height)), pad=pad)


def _card(f, g, style="solid"):
    """The card and its F moved by g: "before" a dashed gray card with a gray F (dashes would not show so
    small a letter), "solid" purple. Returns its edges."""
    card, letter = [g(q) for q in CARD], [g(q) for q in CARD_F]
    if style == "before":
        f.polygon(card, "gray", opacity=0, width=1.1, dashed=True)
        f.polygon(letter, "gray", opacity=0.45, stroke=False)
    else:
        f.polygon(card, "purple", opacity=0.10, width=1.4)
        f.polygon(letter, "purple", opacity=0.4, width=1.1)
    return list(zip(card, card[1:] + card[:1]))


def _covers(f, corners, at):
    """True when the drawing of a flat convex shape of space lies over the point `at`."""
    (x, y), pts = f.project(at), [f.project(q) for q in corners]
    sides = [(b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]) for a, b in zip(pts, pts[1:] + pts[:1])]
    return min(sides) > 0 or max(sides) < 0


def _mid3(p):
    """Where X is after the motion that acts first in checkpoint 3."""
    ch = p["chain"]["show"]
    return tuple(a + b for a, b in zip(_apply(ch["R_first3"], p["chain"]["X"]), ch["t_first3"]))


def _view(vectors):
    """A view of space: its arrows apart, not seen end-on and off the axes, among views that keep x to
    the lower left as in textbooks and see each plane of the axes, where the cards lie, open. The sum
    of `translation` and the two chains of `chains` take `Space.best_view` from all sides: their
    arrows need more room to stand apart."""
    return Space.best_view(vectors, turns=range(-150, -109, 5), tilts=(24, 30, 36), faces=[EX, EY, EZ],
                           axis_lines=True)


def two_motions(p, lang="en"):
    """What A and B each do to the card: turn it about the origin, then shift it by their translation."""
    blocks = {name: _blocks(p["chain"][name]) for name in "AB"}  # the givens, not the after pages' "show"
    view = _view([blocks["A"][1], blocks["B"][1]])
    moved = {name: _move(*blocks[name]) for name in "AB"}
    # one box for both, so they compare; the feet of the guides that `drop` draws as well
    every = CARD + [g(q) for g in moved.values() for q in CARD] + [(*b[1][:2], 0) for b in blocks.values()]
    panels = []
    for name in "AB":
        t, g = tuple(blocks[name][1]), moved[name]
        f = _space(every, view, room=330, high=44)
        f.axes()
        edges = _card(f, _move(I3), "before") + _card(f, g)
        f.drop(t)
        f.arrow((0, 0, 0), t, "gray", width=1.8)
        # the name in the middle of the arrow, or nearer its start where the card lies over the middle
        mid = tuple(v / 2 for v in t)
        if _covers(f, [g(q) for q in CARD], mid):
            mid = tuple(0.3 * v for v in t)
        label = f"t_{name}"
        f.label(mid, label, "gray", **f.place(mid, label, edges + [((0, 0, 0), t)], axes=True,
                                                   inside=[CARD, [g(q) for q in CARD]]))
        panels.append(f)
    return row(*panels, gap=40, captions=[_w(lang)["motion"].format(name=n) for n in "AB"])


def translation(p):
    """t = R_L t_F + t_L: the translation of the first motion turned by the last rotation, then t_L added."""
    ch, c = p["chain"]["show"], p["chain"]
    F, L = c["first3"], c["last3"]
    tF, tL, turned, t = (tuple(ch[k]) for k in ("t_first3", "t_last3", "turned3", "t3"))
    # the triangle of the sum seen open, and the turned arrow away from the one it came from
    n = (turned[1] * tL[2] - turned[2] * tL[1], turned[2] * tL[0] - turned[0] * tL[2], turned[0] * tL[1] - turned[1] * tL[0])
    view = Space.best_view([tF, turned, tL, t], faces=[n] if any(n) else (), axis_lines=True)
    f = _space([tF, turned, t], view, room=300, high=44, pad=34)
    f.axes()
    O = (0, 0, 0)
    f.vector(tF, FAINT["blue"], width=2.4, dashed=True)
    f.vector(turned, "blue", width=2.4)
    f.arrow(turned, t, "orange", width=2.4)
    f.vector(t, "green", width=2.6)
    lines = [(O, tF), (O, turned), (turned, t), (O, t)]
    half = lambda a, b=O: tuple((u + v) / 2 for u, v in zip(a, b))
    along = lambda a, k: tuple(k * u for u in a)
    for at, name, colour in ((tF, f"t_{F}", "blue"), (half(turned), f"R_{L}t_{F}", "blue"),
                             (half(turned, t), f"t_{L}", "orange"), (along(t, 0.7), "t", "green")):
        f.label(at, name, colour, **f.place(at, name, lines, dist=16, axes=True))
    return f


def chains(p):
    """X through checkpoint 4's chain (solid) and through checkpoint 3's (dashed): both stops differ."""
    c, ch = p["chain"], p["chain"]["show"]
    X = tuple(c["X"])
    mid4, end4, end3, mid3 = tuple(ch["mid4"]), tuple(ch["end4"]), tuple(ch["end3"]), _mid3(p)
    f = _space([X, mid4, end4, mid3, end3], Space.best_view([X, mid4, end4, mid3, end3], axis_lines=True), room=330, high=30,
               pad=40)
    f.axes()
    f.arrow(X, mid4, "gray", width=1.8).arrow(mid4, end4, "gray", width=1.8)
    f.arrow(X, mid3, "light", width=1.6, dashed=True).arrow(mid3, end3, "light", width=1.6, dashed=True)
    first4, last4, first3, last3 = c["first4"], c["last4"], c["first3"], c["last3"]
    _points_labels(f, [(X, "X", "green", True), (mid4, f"{first4}X", "gray", False),
                       (end4, f"{last4}{first4}X", "green", False), (mid3, f"{first3}X", "gray", True),
                       (end3, f"{last3}{first3}X", "gray", True)],
                   [(X, mid4), (mid4, end4), (X, mid3), (mid3, end3)], axes=True)
    return f


# ---- words the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    """The steps of checkpoint 1's pipelines in the page's language (the English pages use the
    variant's own words)."""
    if lang != "vi":
        return {}
    t = p["two"]["show"]
    return {"words": {"pipe1_first": VI[t["pipe1"]["first_word"]], "pipe1_last": VI[t["pipe1"]["last_word"]],
                      "pipe2_first": VI[t["pipe2"]["first_word"]]}}
