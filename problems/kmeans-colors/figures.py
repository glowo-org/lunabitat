"""The figure of kmeans-colors (D-020, D-022). The problem has no variants: the function gets p = None.

The subject is colour, so the colours are the data: a pixel is a small dot (or a square of the picture)
in its own colour, a centre a large ringed dot in its own colour, and a line from a pixel to its centre
has the centre's colour. Ink and grays do the rest; no role colours.

On the planes, R runs to the right and G up, and every pixel has the same B, as have the centres, so a
distance on the page is the distance in RGB space, up to scale.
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
BLUE = 40                                    # B of every pixel and centre
START = [(150, 105), (28, 178), (110, 20)]   # (R, G) of the starting centres, each off its group: three leaf pixels join c_0

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"picture": "the picture", "assign": "assign", "update": "update", "painted": "painted"},
    "vi": {"picture": "bức ảnh", "assign": "gán", "update": "cập nhật", "painted": "tô lại"},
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

def _fill(c):
    return rgb((*c, BLUE), 255)


def _image(colours, cell=13):
    w, h = len(PICTURE[0]), len(PICTURE)
    f = canvas(w * cell + 2, h * cell + 2)
    for n, c in enumerate(colours):
        x, y = 1 + n % w * cell, 1 + n // w * cell
        f.polygon([(x, y), (x + cell, y), (x + cell, y + cell), (x, y + cell)], _fill(c), opacity=1, width=0.6)
    return f


def _plane():
    return Plane(x=(0, 265), y=(0, 225), scale=0.7, pad=24).grid(50).axes(names=("R", "G")).numbers(100)


def _centre(f, c, r=5.5):
    f.point(c, color="ink", r=r + 2.4, hollow=True)
    f.point(c, color=_fill(c), r=r)


def _short(f, a, b, gap=9):
    """The end of an arrow from a to the centre b that stops at its ring, `gap` pixels before b."""
    (x0, y0), (x1, y1) = f.px(a), f.px(b)
    t = 1 - gap / max(gap, ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5)
    return a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])


def _names(f, centres, avoid, c1):
    """The centres' names, clear of `avoid`; c_1 has a fixed place, `c1` pixels from its centre."""
    for k, c in enumerate(centres):
        spot = {"offset": c1} if k == 1 else f.place(c, f"c_{k}", avoid, dist=15)
        f.label(c, f"c_{k}", "ink", **spot)


def iteration(p, lang="en"):
    """A picture, one assign and one update step on the cloud of its pixels, and the painting after them."""
    words = WORDS[lang]
    points = _picture()
    labels = _assign(points, START)
    new = _update(points, labels, START)

    a = _plane()
    for q, l in zip(points, labels):
        a.segment(q, START[l], _fill(START[l]), width=0.9)
    for q in points:
        a.point(q, color=_fill(q), r=2.6)
    for c in START:
        _centre(a, c)
    _names(a, START, points + [(q, START[l]) for q, l in zip(points, labels)], c1=(-3, 20))

    b = _plane()
    for q in points:
        b.point(q, color=_fill(q), r=1.5)  # small: points lie above arrows, and would hide them
    for c, d in zip(START, new):
        b.point(c, color="gray", r=4.5, hollow=True)
        b.arrow(c, _short(b, c, d), "ink", width=1.8)
        _centre(b, d)
    _names(b, new, points + list(zip(START, new)), c1=(-9, -20))
    return row(_image(points), a, b, _image([new[l] for l in labels]), gap=16,
               captions=[words["picture"], words["assign"], words["update"], words["painted"]])
