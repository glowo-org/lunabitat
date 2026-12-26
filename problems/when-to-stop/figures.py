"""Figures of when-to-stop (D-020).

One colour for one role on every page: blue is the curve whose best moment is asked, a validation loss or
what a pot is worth; teal what going on brings (what is learned, coins that fall in), orange what it costs
(overfitting, the worth that a coin loses); green what a field asked for, on after pages only; purple the
second pot of the last page; gray are guides, and on the overview the loss on the photos learned from.

Briefs draw the givens only: the loss without numbers on its axes, since its turns are whole epochs; the two
plans as bars, without their losses; the two parts of a loss, never their sum; the coins and the worth of one
coin, never their product. Turns, sums and best moments are drawn on after pages.
"""
import math
from fractions import Fraction as F

from draw import Graph, canvas, row

WORDS = {
    "en": {"epoch": "epoch", "loss": "loss", "validation": "validation loss", "slope": "slope of the loss",
           "own": "photos it learns from", "falls": "falls", "climbs": "climbs",
           "shorter": "shorter run", "longer": "longer run", "learning": "not learned yet", "overfitting": "overfitting",
           "seconds": "seconds", "coins": "coins in the pot", "coin": "worth of one coin", "any": "coins"},
    "vi": {"epoch": "epoch", "loss": "mất mát", "validation": "mất mát trên tập kiểm định", "slope": "độ dốc của mất mát",
           "own": "ảnh mà mạng học", "falls": "giảm", "climbs": "tăng",
           "shorter": "lượt ngắn", "longer": "lượt dài", "learning": "chưa học được", "overfitting": "quá khớp",
           "seconds": "giây", "coins": "đồng xu trong hũ", "coin": "giá trị của một đồng xu", "any": "đồng xu"},
}


# ---- arithmetic

def _exact(p):
    """The variant's decimals as fractions, and what follows from them."""
    e = {k: F(str(p[k])) for k in ("a", "b")}
    total, product = F(2 * p["B"], 3), F(p["C"], 3)     # of the two turns
    root = math.isqrt(int(total**2 / 4 - product))
    e["valley"], e["hump"] = int(total / 2) - root, int(total / 2) + root
    assert e["valley"] + e["hump"] == total and e["valley"] * e["hump"] == product
    e["back"] = e["hump"] + (e["hump"] - e["valley"]) // 2  # as low as in the valley again
    e["R"] = e["a"] / (e["b"] * p["tau"])
    assert e["R"].denominator == 1
    e["t"] = p["tau"] * math.log(e["R"])
    e["t4"], e["full"] = p["n"] - F(p["c"], p["r"]), p["r"] * p["n"]
    return e


def _loss(p, t):
    """The loss of checkpoints 1 and 2, a fraction for a whole epoch."""
    v = p["N"] - p["C"] * t + p["B"] * t * t - t**3
    return F(v, p["D"]) if isinstance(t, int) else v / p["D"]


def _learning(p, t):
    return p["a"] * math.exp(-t / p["tau"])


def _worth(p, t, start=None):
    return ((p["c"] if start is None else start) + p["r"] * t) * math.exp(-t / p["n"])


def _crossing(p):
    """Where the two parts of checkpoint 3 are equal."""
    lo, hi = 0.0, 100.0
    for _ in range(80):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if _learning(p, t) > p["b"] * t else (lo, t)
    return t


def _step(span, most=5):
    """A round step for the numbers of an axis: no more than `most` of them after 0."""
    size = 10.0 ** math.floor(math.log10(span / most))
    return next(k * size for k in (1, 2, 5, 10) if span / (k * size) <= most + 1e-9)


def _ticks(end, most=5):
    s = _step(end, most)
    return [round(k * s, 6) for k in range(int(end / s + 1e-9) + 1)]


# ---- the overview

SHAKE = [0, 3, -4, 2, 5, -3, -2, 4, -5, 1, 4, -3, 2, -4, 5, 1, -3, 4, -2, -5, 3, 2, -4, 5, -1, 3, -3, 4, -2, 1, 2]


def one_run(p, lang="en"):
    """A run of 30 epochs: the loss on its own photos and on the others, both a little shaky."""
    f = Graph((0, 30), (0, 2.5), (460, 190), names=(WORDS[lang]["epoch"], WORDS[lang]["loss"]), xticks=(0, 10, 20, 30), yticks=(0, 1, 2))
    own = [(k, 0.05 + 2.15 * math.exp(-k / 6.5) + 0.006 * SHAKE[-k]) for k in range(31)]
    kept = [(k, 2.2 * math.exp(-k / 4.6) + 0.045 * k + 0.05 * math.exp(-k / 9) + 0.013 * SHAKE[k]) for k in range(31)]
    f.curve(own, color="gray", width=2)
    f.curve(kept, color="blue", width=2.2)
    # the longer Vietnamese name ends before the last climb
    f.note((24, kept[24][1]), WORDS[lang]["validation"], "blue", **({"offset": (22, -18), "anchor": "end"} if lang == "vi" else {"offset": (0, -18)}))
    f.note((24, own[24][1]), WORDS[lang]["own"], "gray", offset=(0, -13))
    return f


# ---- checkpoint 1: where the loss turns

def _span(p):
    """The epochs and the losses to draw of the first loss: up to `end`, with room around."""
    e = _exact(p)
    return e, float(_loss(p, 0)), float(_loss(p, e["valley"])), float(_loss(p, e["hump"]))


def your_run(p, lang="en"):
    """The loss from the start until it falls again, without numbers."""
    e, top, low, high = _span(p)
    end = e["hump"] + 0.36 * (e["hump"] - e["valley"])      # it is still above the valley there
    f = Graph((0, end * 1.04), (low - 0.45 * (top - low), top * 1.03), (440, 190), names=(WORDS[lang]["epoch"], WORDS[lang]["validation"]))
    f.curve(lambda t: _loss(p, float(t)), 0, end, "blue", width=2.4)
    return f


def loss_and_slope(p, lang="en"):
    """The loss with its two flat places, and beside it the slope, below and above 0."""
    e, top, low, high = _span(p)
    v, h = e["valley"], e["hump"]
    end = h + 0.42 * (h - v)
    marks = [(0, "0"), (v, str(v)), (h, str(h))]
    f = Graph((0, end), (low - 0.3 * (top - low), top * 1.02), (285, 190), names=(WORDS[lang]["epoch"], WORDS[lang]["validation"]), xticks=marks)
    for t, y in ((v, low), (h, high)):
        f.segment((t, f.y0), (t, y), "green", width=1.3, dashed=True)
    f.curve(lambda t: _loss(p, float(t)), 0, end, "blue", width=2.2)
    for t, y in ((v, low), (h, high)):
        f.tangent((t, y), 0, "green", length=56, width=2)
        f.point((t, y), color="green", r=4)
    slope = lambda t: (-p["C"] + 2 * p["B"] * t - 3 * t * t) / p["D"]
    peak = slope((v + h) / 2)
    end = h + 0.62 * (h - v)
    # the slope at the start is far below: the frame ends before it, or the climb is too flat to see
    g = Graph((0, end), (-1.1 * peak, 1.45 * peak), (285, 190), names=(WORDS[lang]["epoch"], WORDS[lang]["slope"]), xticks=marks, yticks=(0,), lines=False)
    for a, b, color in ((0, v, "teal"), (v, h, "orange"), (h, end, "teal")):
        g.polygon([(a, 0), *g.curve_points(slope, a, b, 60), (b, 0)], color, opacity=0.16, stroke=False, clip=True)
    g.segment((0, 0), (end, 0), "gray", width=1.4)
    g.curve(slope, 0, end, "blue", width=2.2)
    for t in (v, h):
        g.segment((t, g.y0), (t, 0), "green", width=1.3, dashed=True)
        g.point((t, 0), color="green", r=4)
    out = 0.2246 * (h - v)                          # so far from a turn the slope leaves the frame
    g.note(((v + h) / 2, peak), WORDS[lang]["climbs"], "orange", offset=(0, -12))
    g.note(((v - out) / 2, -0.4 * peak), WORDS[lang]["falls"], "teal")
    g.note(((h + out + end) / 2, -0.4 * peak), WORDS[lang]["falls"], "teal")
    return row(f, g, gap=30)


# ---- checkpoint 2: the whole run

def two_plans(p, lang="en"):
    """The two plans as bars over the epochs, one cell for each epoch."""
    cell, left, high = min(22.0, 470 / p["T2"]), 92, 22
    f = canvas(left + p["T2"] * cell + 24, 108)
    for y, end, name in ((10, p["T1"], "shorter"), (46, p["T2"], "longer")):
        f.note((left - 12, y + high / 2), WORDS[lang][name], "ink", anchor="end")
        for k in range(end):
            x = left + k * cell
            f.polygon([(x, y), (x + cell - 1.5, y), (x + cell - 1.5, y + high), (x, y + high)], "gray", opacity=0.4, stroke=False)
    f.segment((left, 78), (left + p["T2"] * cell, 78), "gray", width=1.2)
    for t in (0, p["T1"], p["T2"]):
        f.segment((left + t * cell, 74), (left + t * cell, 82), "gray", width=1.2)
        f.note((left + t * cell, 94), str(t), "ink")
    return f


def lowest_of_each(p, lang="en"):
    """The curve up to the end of the longer run, with numbers: both ends, both lowest moments."""
    e, top, low, high = _span(p)
    T1, T2, v = p["T1"], p["T2"], e["valley"]
    f = Graph((0, T2 * 1.06), (0, top * 1.05), (460, 220), names=(WORDS[lang]["epoch"], WORDS[lang]["validation"]),
              xticks=[0, v, T1, T2], yticks=_ticks(top * 1.05, 4), lines=False)
    f.segment((0, low), (T2 * 1.06, low), "green", width=1.3, dashed=True)
    f.curve(lambda t: _loss(p, float(t)), 0, T2, "blue", width=2.4)
    for t, name in ((T1, "shorter"), (T2, "longer")):
        y = float(_loss(p, t))
        f.segment((t, 0), (t, y), "gray", width=1.2, dashed=True)
        f.point((t, y), color="ink", r=3.6)
    f.point((v, low), color="green", r=5)
    f.point((T2, float(_loss(p, T2))), color="green", r=5)
    return f


# ---- checkpoint 3: learning and overfitting

def _parts(p, end, top, size, words):
    f = Graph((0, end), (0, top), size, names=(words["epoch"], words["loss"]), xticks=_ticks(end), yticks=_ticks(top))
    f.curve(lambda t: _learning(p, t), 0, end, "teal", width=2.2)
    f.curve(lambda t: p["b"] * t, 0, end, "orange", width=2.2)
    return f


def two_parts(p, lang="en"):
    """What is not learned yet, and what overfitting has added; not their sum."""
    end = 5 * p["tau"]                              # from the givens: the frame must not follow the best moment
    f = _parts(p, end, 1.05 * p["a"], (440, 200), WORDS[lang])
    f.note((0.6 * p["tau"], _learning(p, 0.6 * p["tau"])), WORDS[lang]["learning"], "teal", offset=(12, -4), anchor="start")
    # it ends at its point: a steep line runs into a name that stands above the middle
    f.note((0.86 * end, p["b"] * 0.86 * end), WORDS[lang]["overfitting"], "orange", offset=(0, -13), anchor="end")
    return f


def slopes_cancel(p, lang="en"):
    """The two parts and their sum around the best moment, with the slope of each there."""
    e = _exact(p)
    t, end = e["t"], 1.75 * e["t"]
    low = _learning(p, t) + p["b"] * t
    f = _parts(p, end, min(1.05 * p["a"], 3.2 * low), (460, 250), WORDS[lang])
    f.note((0.88 * end, _learning(p, 0.88 * end)), WORDS[lang]["learning"], "teal", offset=(0, -12))
    f.note((0.88 * end, p["b"] * 0.88 * end), WORDS[lang]["overfitting"], "orange", offset=(0, 18))
    f.segment((t, 0), (t, low), "green", width=1.3, dashed=True)
    f.curve(lambda x: _learning(p, x) + p["b"] * x, 0, end, "blue", width=2.4)
    for y, slope in ((_learning(p, t), -p["b"]), (p["b"] * t, p["b"]), (low, 0)):
        f.tangent((t, y), slope, "green", length=84, width=2.2)
        f.point((t, y), color="green", r=4)
    return f


# ---- checkpoint 4: wait or take it

def pot_and_coin(p, lang="en"):
    """The coins in the pot, and what is left of the worth of one coin; not their product."""
    end = 2 * p["n"]
    f = Graph((0, end), (0, 1.08 * (p["c"] + p["r"] * end)), (250, 170), names=(WORDS[lang]["seconds"], WORDS[lang]["coins"]),
              xticks=_ticks(end, 4), yticks=_ticks(p["c"] + p["r"] * end, 4))
    f.curve(lambda t: p["c"] + p["r"] * t, 0, end, "teal", width=2.4)
    g = Graph((0, end), (0, 1.08), (250, 170), names=(WORDS[lang]["seconds"], WORDS[lang]["coin"]), xticks=_ticks(end, 4), yticks=(0, 0.5, 1))
    g.curve(lambda t: math.exp(-t / p["n"]), 0, end, "orange", width=2.4)
    return row(f, g, gap=40)


def two_pots(p, lang="en"):
    """What each pot is worth over the time, and the coins in the learner's pot until it holds the full number."""
    e, end = _exact(p), 2 * p["n"]
    t, full = float(e["t4"]), e["full"]
    f = Graph((0, end), (0, 1.15 * full), (460, 250), names=(WORDS[lang]["seconds"], WORDS[lang]["any"]),
              xticks=[0, (t, _dec(e["t4"])), end], yticks=[0, p["c"], full], lines=False)
    f.segment((0, full), (end, full), "gray", width=1.3, dashed=True)
    f.segment((0, p["c"]), (t, full), "teal", width=2)
    f.segment((t, 0), (t, full), "green", width=1.3, dashed=True)
    f.curve(lambda x: _worth(p, x, full), 0, end, "purple", width=2.2)
    f.curve(lambda x: _worth(p, x), 0, end, "blue", width=2.4)
    f.point((t, full), color="teal", r=3.6)
    f.point((t, _worth(p, t)), color="green", r=4.4)
    f.point((0, full), color="green", r=4.4)
    return f


# ---- numbers and formulas the pages need that the variant does not hold

def _dec(x) -> str:
    """A fraction that is a short decimal, as one: 1.234, 2."""
    x = F(x)
    s = f"{float(x):.6f}".rstrip("0").rstrip(".")
    assert F(s) == x, x
    return s


def _four(v) -> str:
    """Four decimal places, as the form wants them."""
    return f"{float(v):.4f}"


def show(p):
    e = _exact(p)
    v, h, tau, n = e["valley"], e["hump"], p["tau"], p["n"]
    loss = lambda t: _dec(_loss(p, t))
    cross, low = _crossing(p), _learning(p, e["t"]) + p["b"] * e["t"]
    first_lower = next(k for k in range(h, p["T2"] + 1) if _loss(p, k) < _loss(p, v))
    return {"show": {
        # 1
        "loss": rf"\frac{{{p['N']} - {p['C']}\,t + {p['B']}\,t^2 - t^3}}{{{p['D']}}}",
        "slope": rf"\frac{{-{p['C']} + {2 * p['B']}\,t - 3\,t^2}}{{{p['D']}}}",
        "sum": v + h, "product": v * h, "valley": v, "hump": h,
        # 2
        "L0": loss(0), "Lv": loss(v), "Lh": loss(h), "L1": loss(p["T1"]), "L2": loss(p["T2"]), "back": e["back"],
        "patience": first_lower - v,
        # 3
        "a": _dec(e["a"]), "b": _dec(e["b"]), "falling": rf"{_dec(e['a'])}\,e^{{-t/{tau}}}", "climbing": rf"{_dec(e['b'])}\,t",
        "R": int(e["R"]), "t": _four(e["t"]), "L": _four(low), "cross": f"{cross:.1f}",
        "brings": f"{_learning(p, cross) / tau:.3f}",
        # 4
        "gamma": f"{math.exp(-1 / n):.2f}", "full": e["full"], "t4": _dec(e["t4"]), "V": _four(_worth(p, float(e["t4"]))),
    }}
