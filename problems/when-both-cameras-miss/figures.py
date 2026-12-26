"""Figures of when-both-cameras-miss (D-020).

One colour for one role on every page: orange is a pedestrian that camera A misses, blue one that the second device
misses (camera B), purple one that every device misses, gray or empty one that nobody misses. Briefs draw the log and
the rates as they are given; what they make together stands on the after pages, as areas and bars.

`show(p, lang)` gives the pages the sums, products and fractions that they write out.
"""
from fractions import Fraction

from draw import canvas, cases, row

WORDS = {
    "en": {
        "left": "left crossing: both miss 1", "right": "right crossing: both miss 8",
        "seen by": "seen by {}", "missed by": "missed by {}", "A missed": "A missed", "A saw": "A saw",
        "log": "your log: both miss {}", "level": "independent misses: both miss {}",
        "fog": "fog", "clear": "clear air", "row": "{}: {}% of the pedestrians", "misses": "{} misses", "A": "camera A", "B": "camera B",
        "sensor": "heat sensor", "apart": "each weather alone: both miss {}", "together": "the weather forgotten: both miss {}",
        "all": "all pedestrians", "those": "the pedestrians that A misses",
        "alone": "camera A alone", "three": "three cameras like A", "thermal": "A and the heat sensor", "in fog": "in fog", "in clear": "in clear air", "about": "about {}",
    },
    "vi": {
        "left": "lối bên trái: cùng bỏ sót 1", "right": "lối bên phải: cùng bỏ sót 8",
        "seen by": "{} thấy", "missed by": "{} bỏ sót", "A missed": "A bỏ sót", "A saw": "A thấy",
        "log": "nhật ký của bạn: cùng bỏ sót {}", "level": "nếu độc lập: cùng bỏ sót {}",
        "fog": "sương mù", "clear": "trời quang", "row": "{}: {}% số người đi bộ", "misses": "{} bỏ sót", "A": "camera A", "B": "camera B",
        "sensor": "cảm biến nhiệt", "apart": "từng thời tiết: cùng bỏ sót {}", "together": "quên thời tiết: cùng bỏ sót {}",
        "all": "tất cả người đi bộ", "those": "những người mà A bỏ sót",
        "alone": "camera A một mình", "three": "ba camera như A", "thermal": "A và cảm biến nhiệt",
        "in fog": "trong sương mù", "in clear": "khi trời quang", "about": "khoảng {}",
    },
}


# ---- the overview

ONLY_A, ONLY_B, BOTH = {4, 19, 27, 38, 41, 56, 63, 82, 95}, {8, 12, 25, 33, 49, 58, 70, 77, 91}, {66}  # the left crossing
SAME_A, SAME_B, SAME = {17, 72}, {35, 88}, {3, 21, 29, 44, 50, 68, 81, 96}                              # the right one


def two_crossings(p, lang="en"):
    """100 pedestrians at each of two crossings: the same two rates, and 1 or 8 people that both cameras miss."""
    def people(only_a, only_b, both, step=19):
        f = canvas(10 * step + 60, 10 * step + 4)
        for k in range(100):
            color = "orange" if k in only_a else "blue" if k in only_b else "purple" if k in both else None
            f.point((30 + (k % 10 + 0.5) * step, 2 + (k // 10 + 0.5) * step), color=color or "light", r=6 if color else 4.5, hollow=not color)
        return f
    return row(people(ONLY_A, ONLY_B, BOTH), people(SAME_A, SAME_B, SAME), gap=40, captions=[WORDS[lang]["left"], WORDS[lang]["right"]])


# ---- checkpoint 1: the log

def your_log(p, lang="en"):
    """The four cells as given, in the colours of the overview, without any total."""
    g, W = p["log"], WORDS[lang]
    only_a, only_b = g["a"] - g["both"], g["b"] - g["both"]
    left, top, cell = 110, 30, (120, 42)
    f = canvas(left + 2 * cell[0] + 6, top + 2 * cell[1] + 6)
    f.matrix([[g["n"] - g["a"] - only_b, only_b], [only_a, g["both"]]], at=(left, top), cell=cell, brackets=False,
             fills={(0, 1): "blue", (1, 0): "orange", (1, 1): "purple"})
    for k, name in enumerate(("seen by", "missed by")):
        f.note((left - 12, top + (k + 0.5) * cell[1]), W[name].format("A"), "ink", anchor="end")
        f.note((left + (k + 0.5) * cell[0], 14), W[name].format("B"), "ink")
    return f


def log_and_level(p, lang="en"):
    """After checkpoint 1: the pedestrians cut by A, and in each group the share that B missed: two heights in the log,
    one height if the misses were independent."""
    g, n, W = p["log"], show(p, lang)["one"], WORDS[lang]
    a, level = g["a"] / g["n"], g["b"] / g["n"]

    def box(missed, seen):
        return cases([(a, W["A missed"], [(missed, "", "purple"), (1 - missed, "", "orange")]),
                      (1 - a, W["A saw"], [(seen, "", "blue"), (1 - seen, "", None)])], size=(290, 170))
    return row(box(g["both"] / g["a"], (g["b"] - g["both"]) / (g["n"] - g["a"])), box(level, level), gap=34,
               captions=[W["log"].format(n["both"]), W["level"].format(n["expected"])])


# ---- the rates, as given

def _table(names, rows, heads, lang):
    """Rows of percentages: the name of each on the left, a coloured head above each column."""
    left, top, cell = 204, 30, (130, 36)
    f = canvas(left + len(heads) * cell[0] + 6, top + len(rows) * cell[1] + 6)
    f.matrix([[f"{v}%" for v in r] for r in rows], at=(left, top), cell=cell, brackets=False)
    for k, name in enumerate(names):
        f.note((left - 12, top + (k + 0.5) * cell[1]), name, "ink", anchor="end")
    for k, (name, color) in enumerate(heads):
        f.note((left + (k + 0.5) * cell[0], 14), WORDS[lang]["misses"].format(name), color)
    return f


def _weathers(p, lang):
    W = WORDS[lang]
    return [W["row"].format(W["fog"], p["fog"]), W["row"].format(W["clear"], 100 - p["fog"])]


def by_weather(p, lang="en"):
    W = WORDS[lang]
    return _table(_weathers(p, lang), [[p["a_fog"], p["b_fog"]], [p["a_clear"], p["b_clear"]]], [(W["A"], "orange"), (W["B"], "blue")], lang)


def two_devices(p, lang="en"):
    W = WORDS[lang]
    return _table(_weathers(p, lang), [[p["a_fog"], p["heat"]], [p["a_clear"], p["heat"]]], [(W["A"], "orange"), (W["sensor"], "blue")], lang)


# ---- after 2: one box for each weather, or one box for all

def apart_and_together(p, lang="en"):
    """All pedestrians as an area, twice. Left: fog and clear air side by side, and in each one a column for what A misses,
    cut at the height of what B misses. Right: the same two cameras without the weather, a single column and one height."""
    size, n, W = (300, 190), show(p, lang)["two"], WORDS[lang]
    fog, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))

    def pair(share, a, b):
        return [(share * a, "", [(b, "", "purple"), (1 - b, "", "orange")]), (share * (1 - a), "", [(b, "", "blue"), (1 - b, "", None)])]
    apart = cases(pair(fog, qa, qb) + pair(1 - fog, ra, rb), size)
    edge = 1 + size[0] * fog
    half = 3.3 * len(W["fog"])  # half the width of the name; where it is wider than the fog, the line starts below it
    apart.segment((edge, 4 if 2 * half < edge else 20), (edge, 24 + size[1]), "ink", width=1.8)
    apart.note((max(half, edge / 2), 11), W["fog"], "ink")
    apart.note((edge + (size[0] - edge) / 2, 11), W["clear"], "ink")
    together = cases(pair(1, fog * qa + (1 - fog) * ra, fog * qb + (1 - fog) * rb), size)
    return row(apart, together, gap=30, captions=[W["apart"].format(n["both_short"]), W["together"].format(n["naive_short"])])


# ---- after 3: the miss of A makes the fog wider

def one_miss(p, lang="en"):
    """Two boxes: all pedestrians with the misses of A, and those misses alone with the ones that B misses too."""
    W = WORDS[lang]
    fog, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    after = fog * qa / (fog * qa + (1 - fog) * ra)
    box = lambda share, high, low, color: cases([(share, W["fog"], [(high, "", color), (1 - high, "", None)]),
                                                 (1 - share, W["clear"], [(low, "", color), (1 - low, "", None)])], size=(290, 180))
    return row(box(fog, qa, ra, "orange"), box(after, qb, rb, "purple"), gap=34, between="→", captions=[W["all"], W["those"]])


# ---- after 4: what is left of the misses

def what_is_left(p, lang="en"):
    """A bar for camera A alone and one for each plan, on one scale, each cut into the misses in fog and in clear air."""
    n, W = show(p, lang)["four"], WORDS[lang]
    left, long, high, step = 150, 380, 26, 44
    f = canvas(left + long + 70, 24 + 3 * step - 10)
    unit = long / n["bars"][0][1]
    for k, (name, total, in_fog, text) in enumerate(n["bars"]):
        y, x = 24 + k * step, left
        color = "purple" if k else "orange"
        f.note((left - 12, y + high / 2), W[name], "ink", anchor="end")
        for part, opacity, weather in ((in_fog, 0.5, "fog"), (total - in_fog, 0.16, "clear")):
            corners = [(x, y), (x + part * unit, y), (x + part * unit, y + high), (x, y + high)]
            f.polygon(corners, color, opacity=opacity, stroke=False)
            if k == 0:
                f.note((x + part * unit / 2, 12), W[f"in {weather}"], "gray")
            x += part * unit
        f.note((x + 8, y + high / 2), text, color, anchor="start")
    return f


# ---- numbers for the pages

def _dec(v, least=0) -> str:
    """An exact decimal, with at least `least` digits after the point."""
    v = Fraction(v)
    digits = 0
    while (v * 10**digits).denominator > 1:
        digits += 1
        assert digits <= 8, v
    return f"{float(v):.{max(digits, least)}f}"


def _round(v, digits=4) -> str:
    """Rounded as at school, a half upwards."""
    return f"{Fraction(int(Fraction(v) * 10**digits + Fraction(1, 2)), 10**digits):.{digits}f}"


def _about(v, lang="en", digits=0) -> str:
    """A number of people for a sentence or a figure: whole or with `digits` decimals, after "about" when that rounds it."""
    v = Fraction(v)
    text = _dec(Fraction(_round(v, digits)))
    return text if Fraction(text) == v else WORDS[lang]["about"].format(text)


def _is(v, digits=4) -> str:
    """What follows a fraction in a formula: its decimal, after "=" when that is exact and "\\approx" when it is rounded."""
    v = Fraction(v)
    return f"= {_dec(v)}" if (v * 10**digits).denominator == 1 else rf"\approx {_round(v, digits)}"


def _frac(v: Fraction) -> str:
    return str(v.numerator) if v.denominator == 1 else rf"\frac{{{v.numerator}}}{{{v.denominator}}}"


def show(p, lang="en"):
    F = Fraction
    g = p["log"]
    given, all_b = F(g["both"], g["a"]), F(g["b"], g["n"])
    # the fraction as it is counted, and shortened where that is possible
    counted = rf"\frac{{{g['both']}}}{{{g['a']}}}"
    one = {
        "a": g["a"], "b": g["b"], "n": g["n"], "both": g["both"], "only_b": g["b"] - g["both"], "expected": _dec(g["a"] * all_b),
        "given": counted if _frac(given) == counted else f"{counted} = {_frac(given)}", "given_is": _is(given),
        "all_b": rf"\frac{{{g['b']}}}{{{g['n']}}}", "all_b_is": _is(all_b),
    }

    f, qa, ra, qb, rb, s = (F(p[k], 100) for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear", "heat"))
    c = 1 - f
    a, b, both = f * qa + c * ra, f * qb + c * rb, f * qa * qb + c * ra * rb
    two = {
        "f": _dec(f), "c": _dec(c), "qa": _dec(qa), "ra": _dec(ra), "qb": _dec(qb), "rb": _dec(rb),
        "in_fog": _dec(1000 * f), "in_clear": _dec(1000 * c), "fog_both": _dec(1000 * f * qa * qb), "clear_both": _dec(1000 * c * ra * rb),
        "both": _dec(1000 * both), "a": _dec(a), "b": _dec(b), "naive": _dec(1000 * a * b),
        "both_people": _about(1000 * both, lang), "fog_people": _about(1000 * f * qa * qb, lang),
        "both_short": _about(1000 * both, lang, digits=1), "naive_short": _about(1000 * a * b, lang, digits=1),
    }
    w, after = f * qa / a, both / a
    three = {
        "path_fog": _dec(f * qa), "fog": _frac(w), "not_fog": _frac(1 - w), "fog_is": _is(w),
        "next": _frac(after), "next_is": _is(after), "a_people": _about(1000 * a, lang),
    }
    fog3, clear3 = 1000 * f * qa**3, 1000 * c * ra**3
    four = {
        "fog_three": _dec(fog3), "clear_three": _dec(clear3), "three": _dec(fog3 + clear3), "three_people": _about(fog3 + clear3, lang), "s": _dec(s), "sensor": _dec(1000 * s),
        "thermal": _dec(1000 * a * s), "cubed_is": _is(1000 * a**3),
        "bars": [("alone", float(1000 * a), float(1000 * f * qa), _about(1000 * a, lang, digits=1)),
                 ("three", float(fog3 + clear3), float(fog3), _about(fog3 + clear3, lang, digits=1)),
                 ("thermal", float(1000 * a * s), float(1000 * f * qa * s), _about(1000 * a * s, lang, digits=1))],
    }
    return {"one": one, "two": two, "three": three, "four": four}
