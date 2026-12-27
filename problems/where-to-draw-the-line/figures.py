"""Figures of where-to-draw-the-line (D-020).

One look for one role on every page: a filled orange dot is a photo with a crack, a hollow gray one a photo without;
the three cuts are A blue, B green, C purple. The strip is a graph with the score along the bottom. Below the photos
each cut has a lane of its own, and a thin line falls from every photo through the lanes, so that a cut stands
between two lines. Before an answer the lanes are empty; counts stand on a page only once their cut is found.

`show(p, lang)` gives the pages the counts and fractions they write out.
"""
from fractions import Fraction

from draw import Graph, Handles, equals

NAMES = "ABC"
COLORS = ("blue", "green", "purple")
WORDS = {
    "en": {"score": "score", "cut": "the cut", "alarm": "alarm", "no alarm": "no alarm", "missed": "missed crack", "false": "false alarm",
           "lanes": ("A: no missed crack", "B: no false alarm", "C: at least 2/3 right"),
           "counts": "{} of {} cracks, {} false",
           "recall": "recall", "precision": "precision", "first": "first bridge", "second": "second bridge"},
    "vi": {"score": "điểm số", "cut": "ngưỡng", "alarm": "báo động", "no alarm": "không báo động", "missed": "bỏ sót", "false": "báo nhầm",
           "lanes": ("A: không bỏ sót", "B: không báo nhầm", "C: ít nhất 2/3 đúng"),
           "counts": "{} trong {} vết nứt, {} báo nhầm",
           "recall": "recall", "precision": "precision", "first": "cầu thứ nhất", "second": "cầu thứ hai"},
}
EXAMPLE = [(0.08, 0), (0.21, 0), (0.33, 1), (0.45, 0), (0.62, 0), (0.71, 1), (0.83, 1), (0.94, 1)]  # eight photos; a variant has 16
STEP = 38  # pixels from one lane to the next


def _counts(p):
    """Per cut k (the photos from k on raise an alarm): the cracks found, the false alarms. And the cuts A, B, C."""
    crack, cuts = p["crack"], range(len(p["crack"]))
    found, false = [sum(crack[k:]) for k in cuts], [crack[k:].count(0) for k in cuts]
    a = max(k for k in cuts if found[k] == sum(crack))
    b = min(k for k in cuts if false[k] == 0)
    c = min(k for k in cuts if found[k] >= 2 * false[k])
    return found, false, (a, b, c)


def _middles(p):
    s = p["scores"]
    return [(s[k - 1] + s[k]) / 200 for k in _counts(p)[2]]


# ---- the strip

def _strip(photos, lanes, W, wide=500, falls=True):
    """The photos on a line at height 0, and a lane below it for each name; with `falls`, a line falls from every photo."""
    deep = len(lanes)
    f = Graph((0, 1), (-deep - 0.55, 0.6), size=(wide, round(STEP * (deep + 1.15))), names=(W["score"], ""),
              xticks=[(k / 5, f"{k / 5:g}") for k in range(6)], yticks=[(-k - 1, name) for k, name in enumerate(lanes)], lines=False)
    f.segment((0, 0), (1, 0), "light", width=1.2)
    for k in range(deep):
        f.segment((0, -k - 1), (1, -k - 1), "light", width=1.2)
    for s, crack in photos:
        if deep and falls:
            f.segment((s, 0), (s, -deep - 0.55), "#f4b183" if crack else "#dfe2e7", width=1.4 if crack else 1)
        f.point((s, 0), color="orange" if crack else "gray", r=5.5, hollow=not crack)
    return f


def _photos(p):
    return [(s / 100, c) for s, c in zip(p["scores"], p["crack"])]


def one_cut(p, lang="en"):
    """The overview: eight photos and one cut, with a missed crack and a false alarm."""
    W = WORDS[lang]
    f = Graph((0, 1), (-1, 2.1), size=(520, 118), names=(W["score"], ""), xticks=[(k / 5, f"{k / 5:g}") for k in range(6)], lines=False)
    f.segment((0, 0), (1, 0), "light", width=1.2)
    cut = 0.53
    f.polygon([(cut, -1), (1, -1), (1, 1.5), (cut, 1.5)], "blue", opacity=0.07, stroke=False)
    f.segment((cut, -1), (cut, 1.5), "blue", width=2)
    for s, crack in EXAMPLE:
        f.point((s, 0), color="orange" if crack else "gray", r=6, hollow=not crack)
        if crack != (s >= cut):
            f.note((s, 0), W["missed" if crack else "false"], "ink", offset=(0, 17))
    f.note((cut, 1.5), W["cut"], "blue", offset=(0, -10))
    f.note((cut / 2, 1.1), W["no alarm"], "gray")
    f.note(((1 + cut) / 2, 1.1), W["alarm"], "blue")
    return f


def your_photos(p, lang="en"):
    return _strip(_photos(p), (), WORDS[lang], wide=600)


def place_cuts(p, lang="en"):
    W = WORDS[lang]
    f = _strip(_photos(p), W["lanes"], W, falls=False)
    return Handles(f, "x", [{"at": (1, -k - 1), "name": n, "color": c} for k, (n, c) in enumerate(zip(NAMES, COLORS))], rule=True, beside=True)


def three_cuts(p, lang="en"):
    """The three cuts in place; the coloured part of a lane covers the photos that raise an alarm."""
    W = WORDS[lang]
    f = _strip(_photos(p), NAMES, W, wide=440)
    found, false, cuts = _counts(p)
    ends = []
    for i, (k, x, color) in enumerate(zip(cuts, _middles(p), COLORS)):
        y = -i - 1
        f.polygon([(x, y - 0.24), (1, y - 0.24), (1, y + 0.24), (x, y + 0.24)], color, opacity=0.2, stroke=False)
        f.segment((x, y - 0.42), (x, y + 0.42), color, width=2.6)
        ends.append((y, color, W["counts"].format(found[k], found[0], false[k])))
    return f.end_names(ends)


# ---- recall and precision

def _plane(W, size=(380, 300)):
    ticks = [k / 5 for k in range(6)]
    return Graph((0, 1), (0, 1), size=size, names=(W["recall"], W["precision"]), xticks=ticks, yticks=ticks)


def _points(p, times=1):
    found, false, cuts = _counts(p)
    return [(found[k] / found[0], found[k] / (found[k] + times * false[k])) for k in cuts]


def _named(f, at, name, color, hollow=False):
    """A point with its name beside it, where no curve runs: below on the upper edge, else above."""
    f.point(at, name, color, r=4.6, hollow=hollow, offset=(-9, 13 if at[1] == 1 else -11), anchor="end")


def first_points(p, lang="en"):
    f = _plane(WORDS[lang], (340, 230))
    for at, n, c in zip(_points(p), NAMES, COLORS):
        _named(f, at, n, c, hollow=True)
    return f


def place_points(p, lang="en"):
    """The points of the first bridge are given, hollow; the three to place wait beside the plane."""
    f = _plane(WORDS[lang])
    for at, n, c in zip(_points(p), NAMES, COLORS):
        _named(f, at, n, c, hollow=True)
    return Handles(f, "point", [{"name": n + "′", "color": c} for n, c in zip(NAMES, COLORS)], read=True, beside=True)


def both_curves(p, lang="en"):
    """The points of all cuts on both bridges, joined; A, B and C with the way each has gone."""
    W = WORDS[lang]
    f = _plane(W, (420, 300))
    found, false, _ = _counts(p)
    ends = []
    for times, color, name in ((1, "gray", "first"), (p["times"], "ink", "second")):
        dots = [(t / found[0], t / (t + times * w)) for t, w in zip(found, false) if t]
        for a, b in zip(dots, dots[1:]):
            f.segment(a, b, color, width=1.6)
        ends.append((dots[0][1], color, W[name]))
    for a, b, n, c in zip(_points(p), _points(p, p["times"]), NAMES, COLORS):
        if a == b:
            _named(f, b, f"{n}, {n}'", c)
            continue
        f.arrow(a, b, c, width=2)
        _named(f, a, n, c, hollow=True)
        _named(f, b, n + "'", c)
    return f.end_names(ends)


# ---- the numbers of the pages

def show(p, lang="en"):
    found, false, cuts = _counts(p)
    total, n, size = found[0], p["times"], len(p["crack"])
    rows = []
    for k in cuts:
        t, w = found[k], false[k]
        rows.append({"found": t, "missed": total - t, "false": w, "alarms": t + w, "false_there": n * w, "alarms_there": t + n * w,
                     "here_is": equals(Fraction(t, t + w), 3), "there_is": equals(Fraction(t, t + n * w), 3),
                     "divided_is": equals(Fraction(t, (t + w) * n), 3)})
    a, b, c = cuts
    dip = max(k for k in range(c, b) if 3 * found[k] < 2 * (found[k] + false[k]))
    return {"A": rows[0], "B": rows[1], "C": rows[2], "photos": size,
            "dip": {"found": found[dip], "alarms": size - dip}}
