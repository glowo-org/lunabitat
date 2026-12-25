"""Figures of the-shape-of-a-cloud (D-020), and the numbers its pages show (`show`).

Every picture is an image: x to the right and y down. Keypoints are dots at their coordinates on a
grid of whole pixels; the pixels of a blob are shaded squares, each centred on its whole (x, y).

One colour for one role on every page: ink is the data (keypoints, pixels); green is what the
cloud is summed up in (its mean, its ellipse); blue is the first direction of a page (d_1, then q_1,
the direction of the largest variance, with the long half-axis); orange is the second (d_2, then
q_2, with the short half-axis); gray is a guide (the arrows from the mean, a point dropped on a line).

Briefs draw the givens only. The mean is drawn from checkpoint 2 on, where it is a given; no brief
draws an ellipse, an eigen-direction or the centre of the blob. The clouds come from a table (CLOUDS in
variants.py).

The fixed examples (the two frames of the overview) have no numbers on them, and their clouds are
no variant's.
"""
import math
from fractions import Fraction

from draw import Plane, fit, row, tick_step

WORDS = {
    "en": {"frame": "frame {}", "along": "along ${}$: variance {}"},
    "vi": {"frame": "khung hình {}", "along": "dọc theo ${}$: phương sai {}"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- numbers

def _frac(v) -> str:
    """A number as LaTeX: whole, or a fraction with its sign in front."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return f"{'-' if v < 0 else ''}\\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _plain(v) -> str:
    """A number as a figure writes it: whole, or a/b."""
    v = Fraction(v)
    return (str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}").replace("-", "−")


def _n(v) -> str:
    """A number as a factor of a written product: negative ones in brackets."""
    return f"({v})" if v < 0 else str(v)


def _root_tex(n: int) -> str:
    """The square root of a whole number: whole when it is, else under the root sign."""
    r = math.isqrt(n)
    return str(r) if r * r == n else f"\\sqrt{{{n}}}"


def _unit_tex(v) -> str:
    """The unit vector along the whole vector v, as a column with its length outside."""
    n = v[0] * v[0] + v[1] * v[1]
    r = math.isqrt(n)
    outside = f"\\tfrac{{1}}{{{r}}}" if r * r == n else f"\\tfrac{{1}}{{\\sqrt{{{n}}}}}"
    return f"{outside}\\begin{{bmatrix}} {v[0]} \\\\ {v[1]} \\end{{bmatrix}}"


def _along(C, w) -> Fraction:
    """The variance along the whole vector w, divided by its length: w^T C w / |w|^2."""
    (a, b), (_, c) = C
    return Fraction(a * w[0] * w[0] + 2 * b * w[0] * w[1] + c * w[1] * w[1], w[0] * w[0] + w[1] * w[1])


def _unit(v):
    size = math.hypot(*v)
    return (v[0] / size, v[1] / size)


def _poly(tr, det) -> str:
    return f"\\lambda^2 - {tr}\\lambda + {det}"


def _blob_numbers(p) -> dict:
    """The pixels of the blob as points, their mean, X^T X (fractions), and the smallest whole multiple
    of X^T X with its eigenvalues."""
    cells = [(x, y) for y, line in enumerate(p["mask"]) for x, v in enumerate(line) if v]
    n = len(cells)
    mean = (Fraction(sum(x for x, _ in cells), n), Fraction(sum(y for _, y in cells), n))
    S = [[sum((q[i] - mean[i]) * (q[j] - mean[j]) for q in cells) for j in (0, 1)] for i in (0, 1)]
    k = math.lcm(*(v.denominator for line in S for v in line))
    T = [[int(v * k) for v in line] for line in S]
    tr, det = T[0][0] + T[1][1], T[0][0] * T[1][1] - T[0][1] ** 2
    root = math.isqrt(tr * tr - 4 * det)
    return {"cells": cells, "n": n, "mean": mean, "S": S, "k": k, "T": T, "tr": tr, "det": det,
            "l1": (tr + root) // 2, "l2": (tr - root) // 2}


# ---- the image of the keypoints

def _image(points, room=340, high=34, numbers=True):
    """A piece of the image that holds the points: whole pixels as a grid, y down."""
    x, y, s = fit(points, room=room, high=high, low=12, margin=1)
    f = Plane(x, y, y_down=True, scale=s, pad=26)
    step = tick_step(s)
    f.grid(step)
    if numbers:
        f.numbers(step)
        f.label((x[1], y[1]), "x", "gray", offset=(15, 11))
        f.label((x[0], y[0]), "y", "gray", offset=(-9, -19))
    return f


def _dots(f, p):
    for q in p["P"]:
        f.point(q, color="ink", r=4.0)


def _mean(f, p, avoid, name=True):
    f.point(p["mean"], color="green", r=4.6)
    if name:
        f.label(p["mean"], "\\mu", "green", **f.place(p["mean"], "\\mu", avoid, dist=14))


def keypoints(p, lang="en"):
    """The brief of checkpoint 1: the keypoints, and nothing else."""
    f = _image(p["P"])
    _dots(f, p)
    return f


def centred(p, lang="en"):
    """After checkpoint 1: the mean, and the rows of X as arrows from it."""
    f = _image(p["P"])
    for q in p["P"]:
        f.arrow(p["mean"], q, "gray", width=1.6)
    _dots(f, p)
    _mean(f, p, [*p["P"], *((p["mean"], q) for q in p["P"])])
    return f


def _line_ends(f, p, d):
    m = p["mean"]
    return f.visible(m, (m[0] + d[0], m[1] + d[1]))


def two_directions(p, lang="en"):
    """The brief of checkpoint 2: the cloud, its mean, and the two directions as lines through the mean
    with an arrow of length 1 on each."""
    f = _image(p["P"])
    m = p["mean"]
    units = [_unit(p["w1"]), _unit(p["w2"])]
    lines = [_line_ends(f, p, d) for d in units]
    tips = [(m[0] + d[0], m[1] + d[1]) for d in units]
    for d, colour in zip(units, ("blue", "orange")):
        f.line(m, (m[0] + d[0], m[1] + d[1]), colour, width=1.2)
    for tip, colour in zip(tips, ("blue", "orange")):
        f.arrow(m, tip, colour, width=3.0)
    _dots(f, p)
    avoid = [*p["P"], *lines, *tips]
    f.point(m, color="green", r=4.6)
    for tip, colour, name in zip(tips, ("blue", "orange"), ("d_1", "d_2")):
        f.label(tip, name, colour, **f.place(tip, name, avoid, dist=15))
    f.label(m, "\\mu", "green", **f.place(m, "\\mu", avoid, dist=15))
    return f


def _feet(p, w):
    """Where each keypoint lands on the line through the mean along w."""
    m, d = p["mean"], _unit(w)
    scores = [x[0] * d[0] + x[1] * d[1] for x in p["X"]]
    return [(m[0] + z * d[0], m[1] + z * d[1]) for z in scores]


def _dropped(p, w, colour, frame):
    """One panel of `dropped`: every keypoint and the place where it lands on the line along w."""
    m, feet = p["mean"], _feet(p, w)
    f = _image(frame, room=270, high=30, numbers=False)
    f.line(m, (m[0] + w[0], m[1] + w[1]), colour, width=1.6)
    for q, foot in zip(p["P"], feet):
        f.segment(q, foot, "gray", width=1.2, dashed=True)
    for foot in feet:
        f.point(foot, color=colour, r=3.0)
    _dots(f, p)
    f.point(m, color="green", r=4.6)
    return f


def dropped(p, lang="en"):
    """After checkpoint 2: the keypoints dropped onto the line along d_1, and onto the line along d_2.
    Both panels show the same piece of the image."""
    w = _w(lang)
    frame = [*p["P"], *_feet(p, p["w1"]), *_feet(p, p["w2"])]
    captions = [w["along"].format(f"d_{k}", _plain(_along(p["C"], v))) for k, v in ((1, p["w1"]), (2, p["w2"]))]
    return row(_dropped(p, p["w1"], "blue", frame), _dropped(p, p["w2"], "orange", frame), captions=captions, gap=30)


def two_bars(p, lang="en"):
    """The brief of checkpoint 3: the cloud with the two directions of checkpoint 2, each as a bar that
    reaches one standard deviation from the mean to both sides."""
    m = p["mean"]
    bars = []
    for v in (p["w1"], p["w2"]):
        d, sigma = _unit(v), math.sqrt(_along(p["C"], v))
        bars.append(((m[0] - sigma * d[0], m[1] - sigma * d[1]), (m[0] + sigma * d[0], m[1] + sigma * d[1])))
    f = _image([*p["P"], *(e for bar in bars for e in bar)])
    for bar, colour in zip(bars, ("blue", "orange")):
        f.segment(*bar, colour, width=3.2)
        for end in bar:
            f.point(end, color=colour, r=2.6)
    _dots(f, p)
    avoid = [*p["P"], *bars]
    f.point(m, color="green", r=4.6)
    for bar, colour, name in zip(bars, ("blue", "orange"), ("d_1", "d_2")):
        f.label(bar[1], name, colour, **f.place(bar[1], name, avoid, dist=14))
    f.label(m, "\\mu", "green", **f.place(m, "\\mu", avoid, dist=15))
    return f


def _axes_of(mean, v1, v2, var1, var2):
    """The two half-axes of the ellipse around `mean`, as vectors: the long one pointing to the right."""
    q1, q2 = _unit(v1), _unit(v2)
    if q1[0] < 0:
        q1 = (-q1[0], -q1[1])
    return ((math.sqrt(var1) * q1[0], math.sqrt(var1) * q1[1]), (math.sqrt(var2) * q2[0], math.sqrt(var2) * q2[1]))


def _ellipse(f, mean, long, short, avoid, names):
    """The ellipse of a cloud on `f`, with its two half-axes and their lengths."""
    ends = [(mean[0] + h[0], mean[1] + h[1]) for h in (long, short)]
    f.ellipse(mean, long, short, "green", opacity=0.10, width=2.0)
    for end, colour in zip(ends, ("blue", "orange")):
        f._line(f.px(mean), f.px(end), colour, 3.2, layer=3)
    f.right_angle(mean, ends[0], ends[1], size=8)
    f.point(mean, color="green", r=4.6)
    avoid = [*avoid, (mean, ends[0]), (mean, ends[1]), *Plane.ellipse_segments(mean, long, short)]
    for end, colour, name in zip(ends, ("blue", "orange"), names):
        mid = ((mean[0] + end[0]) / 2, (mean[1] + end[1]) / 2)
        f.label(mid, name, colour, **f.place(mid, name, avoid, dist=12))


def _root_name(n) -> str:
    """A half-axis on a figure: the root of the variance n, whole when it is."""
    n = Fraction(n)
    if n.denominator == 1:
        r = math.isqrt(n.numerator)
        return str(r) if r * r == n else f"√{n.numerator}"
    return f"{math.sqrt(n):.2f}"


def cloud_ellipse(p, lang="en"):
    """After checkpoint 3: the ellipse of the cloud around the mean, and its two half-axes."""
    m = p["mean"]
    long, short = _axes_of(m, p["v1"], p["v2"], p["lam1"], p["lam2"])
    f = _image([*p["P"], *Plane.ellipse_points(m, long, short)], room=360)
    _dots(f, p)
    _ellipse(f, m, long, short, p["P"], (_root_name(p["lam1"]), _root_name(p["lam2"])))
    return f


# ---- the blob

def _mask(p, opacity, scale=36):
    """The image of the blob: its pixels as shaded squares, the columns numbered along the bottom
    and the rows along the left."""
    high, wide = len(p["mask"]), len(p["mask"][0])
    f = Plane((-0.5, wide - 0.5), (-0.5, high - 0.5), y_down=True, scale=scale, pad=26)
    for k in range(wide + 1):
        f.segment((k - 0.5, -0.5), (k - 0.5, high - 0.5), "light", width=1)
    for k in range(high + 1):
        f.segment((-0.5, k - 0.5), (wide - 0.5, k - 0.5), "light", width=1)
    for y, line in enumerate(p["mask"]):
        for x, v in enumerate(line):
            if v:
                f.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], "ink",
                          opacity=opacity, stroke=False)
    f.numbers(1)
    f.label((wide - 0.5, high - 0.5), "x", "gray", offset=(15, 11))
    f.label((-0.5, -0.5), "y", "gray", offset=(-9, -14))
    return f


def blob(p, lang="en"):
    """The brief of checkpoint 4: the blob, and nothing else."""
    return _mask(p, 0.62)


def blob_axes(p, lang="en"):
    """After checkpoint 4: the blob with its centre, its long axis and the ellipse of its pixels."""
    b = _blob_numbers(p)
    f = _mask(p, 0.26)
    mean = (float(b["mean"][0]), float(b["mean"][1]))
    v1 = p["bdir"]
    v2 = (-v1[1], v1[0])
    long, short = _axes_of(mean, v1, v2, b["l1"] / (b["k"] * b["n"]), b["l2"] / (b["k"] * b["n"]))
    f.line(mean, (mean[0] + v1[0], mean[1] + v1[1]), "blue", width=1.2)
    _ellipse(f, mean, long, short, [], ("", ""))
    return f


# ---- the overview

def _frame_of(centre, half, angle, marks):
    """One frame of the overview: an object as a turned rectangle, and the keypoints matched on it,
    each given in the object's own coordinates (from -1 to 1 along its two sides)."""
    f = Plane((0, 12), (0, 8), y_down=True, scale=23, pad=8)
    f.polygon([(0, 0), (12, 0), (12, 8), (0, 8)], "gray", opacity=0.04, width=1.2)
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))

    def at(u, v):
        x, y = u * half[0], v * half[1]
        return (centre[0] + c * x - s * y, centre[1] + s * x + c * y)

    f.polygon([at(-1, -1), at(1, -1), at(1, 1), at(-1, 1)], "gray", opacity=0.14, width=1.4)
    for u, v in marks:
        f.point(at(u, v), color="ink", r=3.2)
    return f


FIRST = ((-0.8, -0.6), (-0.5, 0.5), (-0.1, -0.2), (0.2, 0.7), (0.5, -0.7), (0.8, 0.1), (-0.85, 0.75), (0.05, -0.8))
SECOND = ((-0.8, -0.6), (-0.1, -0.2), (0.2, 0.7), (0.5, -0.7), (0.8, 0.1), (0.05, -0.8), (-0.4, 0.1), (0.75, 0.75),
          (-0.7, 0.2), (0.4, 0.2), (-0.3, -0.75))


def two_frames(p, lang="en"):
    """The overview: the keypoints matched on one object in two frames (fixed examples, no numbers)."""
    w = _w(lang)
    return row(_frame_of((3.6, 4.6), (2.2, 1.3), -12, FIRST), _frame_of((7.6, 3.9), (3.1, 1.8), 28, SECOND),
               captions=[w["frame"].format(1), w["frame"].format(2)], gap=26)


# ---- numbers the pages need that the variant does not hold

def show(p, lang="en"):
    """Everything the pages write besides the givens, under `sh`, as whole numbers or LaTeX ready for
    the templates."""
    n, (a, b), (_, c) = p["n"], p["C"][0], p["C"][1]
    mx, my = p["mean"]
    l1, l2, v1, v2 = p["lam1"], p["lam2"], p["v1"], p["v2"]
    sh = {
        # checkpoint 1: the product without the centring, P^T P / n = C + mean mean^T
        "raw": [[a + mx * mx, b + mx * my], [b + mx * my, c + my * my]],
        # whether every keypoint has a product (x - mu_x)(y - mu_y) of the sign of the covariance
        "all_agree": all(x[0] * x[1] * b > 0 for x in p["X"]),
    }
    # checkpoint 2
    for k, w in ((1, p["w1"]), (2, p["w2"])):
        size = w[0] * w[0] + w[1] * w[1]
        sh[f"d{k}"] = _unit_tex(w)
        sh[f"var{k}"] = _frac(_along(p["C"], w))
        sh[f"var{k}_big"] = sh[f"var{k}"].replace("tfrac", "frac")      # in a formula on a line of its own
        sh[f"sum{k}"] = (f"\\frac{{{a} \\cdot {_n(w[0])}^2 + 2 \\cdot {_n(b)} \\cdot {_n(w[0])} \\cdot {_n(w[1])} "
                         f"+ {c} \\cdot {_n(w[1])}^2}}{{{size}}}")
    # the first direction once more, the long way: the scores times |w|, and the mean of their squares
    w = p["w1"]
    size = w[0] * w[0] + w[1] * w[1]
    scores = [w[0] * x[0] + w[1] * x[1] for x in p["X"]]
    sh.update({
        "len1": _root_tex(size), "scores1": ",\\ ".join(str(z) for z in scores),
        "squares1": f"\\frac{{{' + '.join(str(z * z) for z in scores)}}}{{{size} \\cdot {n}}}",
        "diag1": _frac(Fraction(a * w[0] * w[0] + c * w[1] * w[1], size)),
        "cross1": _frac(abs(Fraction(2 * b * w[0] * w[1], size))), "cross1_less": b * w[0] * w[1] < 0,
    })
    # checkpoint 3
    det = a * c - b * b
    sh.update({
        "poly": _poly(a + c, det), "factored": f"(\\lambda - {l1})(\\lambda - {l2})",
        "q1": _unit_tex(v1), "q2": _unit_tex(v2),
        "half1": _root_tex(l1), "half2": _root_tex(l2),
        "half1_dec": "" if math.isqrt(l1) ** 2 == l1 else f"{math.sqrt(l1):.2f}",
        "half2_dec": "" if math.isqrt(l2) ** 2 == l2 else f"{math.sqrt(l2):.2f}",
        "inv1": f"{1 / math.sqrt(l1):.2f}", "inv2": f"{1 / math.sqrt(l2):.2f}",
        "span": max(max(q[k] for q in p["P"]) - min(q[k] for q in p["P"]) for k in (0, 1)),
    })
    # checkpoint 4
    blob = _blob_numbers(p)
    S, T, d = blob["S"], blob["T"], p["bdir"]
    theta = math.degrees(math.atan2(2 * T[0][1], T[0][0] - T[1][1]) / 2)
    sh.update({
        "bmean": f"\\left({_frac(blob['mean'][0])},\\ {_frac(blob['mean'][1])}\\right)",
        "bS": [[_frac(v) for v in line] for line in blob["S"]], "bk": blob["k"], "bT": T,
        "bpoly": _poly(blob["tr"], blob["det"]), "bfactored": f"(\\lambda - {blob['l1']})(\\lambda - {blob['l2']})",
        "bl1": blob["l1"], "bl2": blob["l2"],
        # the ratio once more, when the fraction of the two eigenvalues can be reduced
        "bratio_more": "" if blob["l2"] != 1 and math.gcd(blob["l1"], blob["l2"]) == 1
        else " = " + _frac(Fraction(blob["l1"], blob["l2"])).replace("tfrac", "frac"),
        "atan": f"\\tfrac12 \\operatorname{{atan2}}({_frac(2 * S[0][1])},\\ {_frac(S[0][0] - S[1][1])})",
        "theta": f"{theta:.1f}",
        "bswap": [d[1], d[0]] if d[1] > 0 else [-d[1], -d[0]],
    })
    return {"sh": sh}
