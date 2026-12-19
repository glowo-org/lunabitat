"""Figures of kmeans-colors (D-020). The problem has no variants: every function gets p = None.

The subject is colour, so the colours are the data: a pixel is a small dot (or a square of the picture)
in its own colour, a centre a large ringed dot in its own colour, and a line from a pixel to its centre
has the centre's colour. Ink and grays do the rest; no role colours.

On the planes, R runs to the right and G up, and every pixel of a figure has the same B, so a distance
on the page is the distance in RGB space, up to scale.
"""
import random

from draw import Plane, canvas, rgb, row

# A picture of 12 x 9 pixels: tomatoes (t) and leaves (l) over dark soil (s).
PICTURE = ["lllsslllssss",
           "llttsslltts.",
           "lttttslttttl",
           "lttttlsttttl",
           "slttllssttll",
           "sslllsssslls",
           "ssslttslsssl",
           "sllttttllsll",
           "lllttttlllll"]
KINDS = {"t": ((214, 62), 24), "l": ((82, 162), 26), "s": ((52, 44), 18), ".": ((52, 44), 18)}  # (R, G), spread
BLUE = 40                                    # B of every pixel of the picture
START = [(95, 178), (74, 151), (45, 39)]        # (R, G) of the starting centres: two leaf pixels and a soil pixel
ROUNDS = 10                                  # enough for the picture's labels to stop changing (they stop by the 4th)

# `empty_centre`: B = 0. One pixel belongs to c_0 at first; then c_0 moves away, and c_1 wins it.
EMPTY_PIXELS = [(30, 30), (60, 40), (50, 80), (90, 60), (170, 150)]
EMPTY_START = [(150, 100), (240, 200)]

EXAMPLE = [(0, 0, 0), (20, 40, 0), (60, 120, 0), (100, 200, 0)]  # the statement's Example
EXAMPLE_START = [(0, 0, 0), (20, 40, 0)]

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"picture": "the picture", "cloud": "its pixels in the plane of R and G", "painted": "painted with 3 colours",
           "assign": "assign", "update": "update", "again": "assign again",
           "first": "iteration 1", "second": "iteration 2, assign", "last": "iteration 2",
           "stays": "no pixel: stays", "pixels": "pixels", "before": "centres", "after": "centres, moved",
           "paint": "painted, if you", "paint2": "stop here"},
    "vi": {"picture": "bức ảnh", "cloud": "các pixel trong mặt phẳng R và G", "painted": "tô lại bằng 3 màu",
           "assign": "gán", "update": "cập nhật", "again": "gán lần nữa",
           "first": "vòng 1", "second": "vòng 2, bước gán", "last": "vòng 2",
           "stays": "không có pixel: đứng yên", "pixels": "pixel", "before": "tâm", "after": "tâm, sau khi dời",
           "paint": "màu tô, nếu", "paint2": "dừng ở đây"},
}


# ---- k-means on a few points, as the statement defines it

def _assign(points, centres):
    def far(q, c):
        return sum((a - b) ** 2 for a, b in zip(q, c))
    return [min(range(len(centres)), key=lambda k: far(q, centres[k])) for q in points]


def _update(points, labels, centres):
    out = []
    for k, c in enumerate(centres):
        mine = [q for q, l in zip(points, labels) if l == k]
        out.append(tuple(sum(v) / len(mine) for v in zip(*mine)) if mine else c)
    return out


def _picture():
    """The (R, G) of every pixel of PICTURE, row by row: the colour of its kind, with some noise."""
    rng = random.Random(5)
    out = []
    for line in PICTURE:
        for kind in line:
            (r, g), d = KINDS[kind]
            light = rng.uniform(-d, d)  # light and shade move both channels together
            out.append((round(r + light + rng.uniform(-d, d) / 2), round(g + light + rng.uniform(-d, d) / 2)))
    return out


# ---- drawing

def _fill(c, blue=BLUE):
    return rgb((*c[:2], blue), 255)


def _image(colours, cell=19):
    w, h = len(PICTURE[0]), len(PICTURE)
    f = canvas(w * cell + 2, h * cell + 2)
    for n, c in enumerate(colours):
        x, y = 1 + n % w * cell, 1 + n // w * cell
        f.polygon([(x, y), (x + cell, y), (x + cell, y + cell), (x, y + cell)], _fill(c), opacity=1, width=0.6)
    return f


def _plane(scale=0.84):
    f = Plane(x=(0, 260), y=(0, 260), scale=scale, pad=26)
    return f.grid(50).axes(names=("R", "G")).numbers(100)


def _links(f, points, labels, centres, blue=BLUE, width=1.1):
    for q, l in zip(points, labels):
        f.segment(q, centres[l], _fill(centres[l], blue), width=width)


def _pixels(f, points, blue=BLUE, r=3.2):
    for q in points:
        f.point(q, color=_fill(q, blue), r=r)


def _centre(f, c, fill, r=6):
    f.point(c, color="ink", r=r + 2.6, hollow=True)
    f.point(c, color=fill, r=r)


def _short(f, a, b, gap=10):
    """The end of an arrow from a to the centre b that stops at its ring, `gap` pixels before b."""
    (x0, y0), (x1, y1) = f.px(a), f.px(b)
    t = 1 - gap / max(gap, ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5)
    return a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])


def _names(f, centres, avoid, above=()):
    """The centres' names, clear of `avoid`; those of the indices `above` straight over their centre."""
    for k, c in enumerate(centres):
        spot = {"offset": (0, -24)} if k in above else f.place(c, f"c_{k}", avoid, dist=14)
        f.label(c, f"c_{k}", "ink", **spot)


# ---- the opening: a picture, its colours as points, and the picture painted with three of them

def palette(p, lang="en"):
    words = WORDS[lang]
    points, centres = _picture(), START
    for _ in range(ROUNDS):
        labels = _assign(points, centres)
        centres = _update(points, labels, centres)
    f = _plane()
    _pixels(f, points)
    for c in centres:
        _centre(f, c, _fill(c))
    _names(f, centres, points + [(q[0], 20) for q in points])  # off the name of the R axis
    return row(_image(points), f, _image([centres[l] for l in labels]), gap=26,
               captions=[words["picture"], words["cloud"], words["painted"]])


# ---- one iteration on the same pixels, and the assign step after it

def two_steps(p, lang="en"):
    words = WORDS[lang]
    points, old = _picture(), START
    labels = _assign(points, old)
    new = _update(points, labels, old)

    a = _plane()
    _links(a, points, labels, old)
    _pixels(a, points)
    for c in old:
        _centre(a, c, _fill(c))
    _names(a, old, points + [(q, old[l]) for q, l in zip(points, labels)])

    b = _plane()
    _pixels(b, points, r=1.2)  # small: points lie above arrows, and would hide them
    for c, d in zip(old, new):
        b.point(c, color="gray", r=5, hollow=True)
        b.arrow(c, _short(b, c, d), "ink", width=2)
        _centre(b, d, _fill(d))
    _names(b, new, points + list(zip(old, new)))

    c = _plane()
    again = _assign(points, new)
    _links(c, points, again, new)
    _pixels(c, points)
    for d in new:
        _centre(c, d, _fill(d))
    _names(c, new, points + [(q, new[l]) for q, l in zip(points, again)], above=[0])
    return row(a, b, c, gap=14, captions=[words["assign"], words["update"], words["again"]])


# ---- a centre without pixels stays, and may win one later

def empty_centre(p, lang="en"):
    words = WORDS[lang]
    old = EMPTY_START
    labels = _assign(EMPTY_PIXELS, old)
    new = _update(EMPTY_PIXELS, labels, old)

    a = _plane(1.0)
    _links(a, EMPTY_PIXELS, labels, old, 0, 1.4)
    _pixels(a, EMPTY_PIXELS, 0, 4.5)
    a.arrow(old[0], new[0], "ink", width=2.2)
    _centre(a, old[0], _fill(old[0], 0))
    _centre(a, old[1], _fill(old[1], 0))
    a.label(old[0], "c_0", "ink", offset=(16, 8), anchor="start")
    a.label(old[1], "c_1", "ink", offset=(0, -24))
    a.note(old[1], words["stays"], "ink", offset=(12, 20), anchor="end")

    b = _plane(1.0)
    _links(b, EMPTY_PIXELS, _assign(EMPTY_PIXELS, new), new, 0, 1.4)
    _pixels(b, EMPTY_PIXELS, 0, 4.5)
    for c in new:
        _centre(b, c, _fill(c, 0))
    b.label(new[0], "c_0", "ink", offset=(12, -14), anchor="start")
    b.label(new[1], "c_1", "ink", offset=(0, -24))
    return row(a, b, gap=40, captions=[words["first"], words["second"]])


# ---- the Example, iteration by iteration

def example_steps(p, lang="en"):
    """The four colours lie on one line of RGB space, so a distance along the page is a distance between
    colours. From top to bottom: the pixels joined to their centres, the centres' move, and what each
    pixel would be painted if this were the last iteration."""
    words = WORDS[lang]
    centres, panels = EXAMPLE_START, []
    for n in range(2):
        labels = _assign(EXAMPLE, centres)
        moved = _update(EXAMPLE, labels, centres)
        left = 144 if n == 0 else 34
        f = canvas(left + 270 + 36, 290)

        def at(c, y):
            return left + 2.7 * c[0], y

        def text(c):
            return "(" + ", ".join(f"{v:g}" for v in c) + ")"

        rows = {"pixels": 40, "before": 110, "after": 180, "paint": 250}
        if n == 0:
            for name, y in rows.items():
                f.note((left - 44, y - (8 if name == "paint" else 0)), words[name], "gray", anchor="end")
            f.note((left - 44, rows["paint"] + 8), words["paint2"], "gray", anchor="end")
        for q, l in zip(EXAMPLE, labels):
            f.segment(at(q, rows["pixels"]), at(centres[l], rows["before"]), _fill(centres[l], 0), width=1.8)
            f.point(at(q, rows["pixels"]), color=_fill(q, 0), r=5.5)
            f.note(at(q, rows["pixels"]), text(q), "ink", offset=(0, -20))
            x, y = at(q, rows["paint"])
            f.swatch((x - 15, y - 15), 30, _fill(moved[l], 0))
        for k, (c, d) in enumerate(zip(centres, moved)):
            x, y = at(d, rows["after"])
            start = at(c, rows["before"])
            f.arrow(start, _short(f, start, (x, y)), "ink", width=1.8)
            _centre(f, at(c, rows["before"]), _fill(c, 0))
            _centre(f, (x, y), _fill(d, 0))
            f.label(at(c, rows["before"]), f"c_{k}", "ink", offset=(-14, 4), anchor="end")
            f.note((x, y), text(d), "ink", offset=(0, 21))
        panels.append(f)
        centres = moved
    return row(*panels, gap=24, captions=[words["first"], words["last"]])
