"""Figures of events-gate (D-020).

One colour for one role on every page: purple is a question that has leaked, blue one that model A gets right, orange one that
B gets right, green what a page works out: the questions that are neither leaked nor hard, the pairs without a leak, and what
both models get right. A gate checks, so its briefs draw the givens only: a question and its follow-up, the three numbers
about A as bars, the scores as a table. What they make together stands on the after pages, as areas. No widget.

`show(p, lang)` gives the pages the sums, products and fractions that they write out, and the two scores of A.
"""
from fractions import Fraction

from draw import canvas, cases, row

WORDS = {
    "en": {
        "texts": "training texts", "test": "the test",
        "question": "a question of the test", "follow-up": "its follow-up", "ask": "Which metal is liquid at room temperature?",
        "asked": ["Which metal is liquid at", "room temperature? Mercury."], "ask next": "What is its chemical symbol?",
        "rate": "the follow-up has leaked", "after leaked": "after a question that has leaked", "after clean": "after a question that has not",
        "leaked": "leaked", "clean": "clean", "no leak": "no leak", "neither": "not leaked, not hard: {}", "no leaks": "no leak: {}",
        "all": "all questions", "A right": "A gets them right", "have leaked": "they have leaked", "both": "both",
        "whole": "whole test: {}", "leaked questions": "leaked questions", "clean questions": "clean questions", "gets right": "{} gets right",
        "right": "right", "wrong": "wrong", "B right": "B is right", "B wrong": "B is wrong", "before": "before: {}",
        "by question": "sorted by the question", "by answer": "sorted by the answer of B",
        "on all": "all questions, B is right: {}", "on A": "A is right, B is right: {}", "about": "about {}",
    },
    "vi": {
        "texts": "văn bản huấn luyện", "test": "đề thi",
        "question": "một câu hỏi của đề", "follow-up": "câu hỏi nối tiếp của nó", "ask": "Kim loại nào lỏng ở nhiệt độ phòng?",
        "asked": ["Kim loại nào lỏng ở nhiệt độ", "phòng? Thuỷ ngân."], "ask next": "Ký hiệu hoá học của nó là gì?",
        "rate": "câu nối tiếp bị lộ", "after leaked": "sau một câu hỏi đã bị lộ", "after clean": "sau một câu hỏi không bị lộ",
        "leaked": "bị lộ", "clean": "sạch", "no leak": "không câu nào bị lộ", "neither": "sạch, không khó: {}", "no leaks": "không câu nào bị lộ: {}",
        "all": "tất cả câu hỏi", "A right": "A trả lời đúng", "have leaked": "đã bị lộ", "both": "cả hai",
        "whole": "cả đề: {}", "leaked questions": "câu hỏi bị lộ", "clean questions": "câu hỏi sạch", "gets right": "{} trả lời đúng",
        "right": "đúng", "wrong": "sai", "B right": "B đúng", "B wrong": "B sai", "before": "trước: {}",
        "by question": "xếp theo câu hỏi", "by answer": "xếp theo câu trả lời của B",
        "on all": "tất cả câu hỏi, B đúng: {}", "on A": "A đúng, B đúng: {}", "about": "khoảng {}",
    },
}


def _card(f, x, y, width, height, color="gray", opacity=0.05):
    f.polygon([(x, y), (x + width, y), (x + width, y + height), (x, y + height)], color, opacity=opacity, width=1)


def _text_line(f, x, y, width):
    """A line of text that cannot be read."""
    f.segment((x, y), (x + width, y), "light", width=5)


# ---- the overview

def leak(p, lang="en"):
    """A page of training texts and a test: the same question stands in both."""
    W = WORDS[lang]
    f = canvas(620, 176)
    f.note((6, 11), W["texts"], "ink", anchor="start")
    f.note((330, 11), W["test"], "ink", anchor="start")
    _card(f, 5, 24, 250, 148)
    for k, wide in enumerate((218, 226, 150)):
        _text_line(f, 18, 42 + 17 * k, wide)
    _card(f, 12, 88, 236, 38, "purple", 0.16)
    for k, text in enumerate(W["asked"]):
        f.note((20, 98 + 17 * k), text, "ink", anchor="start")
    for k, wide in enumerate((222, 130)):
        _text_line(f, 18, 143 + 17 * k, wide)
    for k, wide in enumerate((190, None, 226, 160)):
        y = 24 + 38 * k
        _card(f, 330, y, 285, 34, "gray" if wide else "purple", 0.05 if wide else 0.16)
        f.note((343, y + 17), str(k + 1), "gray")
        if wide:
            _text_line(f, 358, y + 17, wide)
        else:
            f.note((358, y + 17), W["ask"], "ink", anchor="start")
    f.arrow((327, 80), (250, 100), "purple", width=1.8)
    return f


# ---- checkpoint 1

def question_and_follow_up(p, lang="en"):
    """One question with its follow-up, and how often the follow-up has leaked, as given."""
    W = WORDS[lang]
    f = canvas(620, 182)
    for x, wide, name, text in ((5, 280, "question", "ask"), (355, 260, "follow-up", "ask next")):
        f.note((x + 1, 11), W[name], "gray", anchor="start")
        _card(f, x, 22, wide, 38)
        f.note((x + wide / 2, 41), W[text], "ink")
    f.arrow((289, 41), (351, 41), "gray", width=1.6)
    left, top, cell = 336, 104, (150, 36)
    f.note((left + cell[0] / 2, top - 13), W["rate"], "purple")
    f.matrix([[f"{p['after_leaked']}%"], [f"{p['after_clean']}%"]], at=(left, top), cell=cell, brackets=False)
    for k, name in enumerate(("after leaked", "after clean")):
        f.note((left - 12, top + (k + 0.5) * cell[1]), W[name], "ink", anchor="end")
    return f


SHEET = {100: (10, 19), 200: (10, 14), 250: (10, 13), 400: (16, 12), 500: (20, 11)}  # rows, and pixels to a square


def none_is_green(p, lang="en"):
    """After checkpoint 1: the test as a sheet of squares, leaked ones purple and hard ones with a dot; and all pairs of a question
    and its follow-up as one box. Green is what has neither, and what has no leak."""
    W = WORDS[lang]
    n, one = p["n"], show(p, lang)["one"]
    rows, step = SHEET[n]
    f = canvas(n // rows * step + 2, rows * step + 2)
    for k in range(n):  # column by column: leaked only, both, hard only, neither
        x, y = 1 + k // rows * step, 1 + k % rows * step
        leaked, hard = k < p["leaked"], p["leaked"] - p["hard_leaked"] <= k < p["leaked"] - p["hard_leaked"] + p["hard"]
        color = "purple" if leaked else "gray" if hard else "green"
        s = step - 2
        f.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color, opacity=0.08 if color == "gray" else 0.3, width=0.8)
        if hard:
            f.point((x + s / 2, y + s / 2), color="ink", r=1.9 if step > 12 else 1.6)
    a, u, m = p["leaked"] / n, p["after_leaked"] / 100, p["after_clean"] / 100
    pairs = cases([(a, W["leaked"], [(u, "", "purple"), (1 - u, "", "purple")]),
                   (1 - a, W["clean"], [(m, "", "purple"), (1 - m, W["no leak"], "green")])], size=(250, 180))
    return row(f, pairs, gap=44, captions=[W["neither"].format(one["neither"]), W["no leaks"].format(one["none"])])


# ---- checkpoint 2

def three_numbers(p, lang="en"):
    """What the makers know about A, as bars on one scale: the whole test is the frame on top."""
    W = WORDS[lang]
    left, long, high, step = 126, 400, 22, 34
    f = canvas(left + long + 60, 4 * step + 2)
    unit = "%" if p["mode"] == "percent" else ""
    for k, (name, number, color) in enumerate((("all", p["n"], None), ("A right", p["right"], "blue"), ("have leaked", p["leaked"], "purple"),
                                               ("both", p["right_leaked"], "ink"))):
        y, wide = 6 + k * step, long * number / p["n"]
        f.note((left - 12, y + high / 2), W[name], "ink", anchor="end")
        f.polygon([(left, y), (left + wide, y), (left + wide, y + high), (left, y + high)], color or "gray", opacity=0.3 if color else 0.04,
                  stroke=not color, width=1)
        f.note((left + wide + 8, y + high / 2), f"{number}{unit}", "ink", anchor="start")
    return f


def two_scores(p, lang="en"):
    """After checkpoint 2: the test cut into leaked and clean questions, and in each group the share that A gets right."""
    W = WORDS[lang]
    n, size = show(p, lang), (440, 190)
    a, on, off, r = p["leaked"] / p["n"], n["a_leaked"] / 100, n["a_clean"] / 100, p["right"] / p["n"]
    f = cases([(a, W["leaked"], [(on, "", "blue"), (1 - on, "", None)]), (1 - a, W["clean"], [(off, "", "blue"), (1 - off, "", None)])], size)
    base = 24 + size[1]
    for x, score in ((a / 2, n["two"]["on"]), ((1 + a) / 2, n["two"]["off"])):
        f.note((1 + size[0] * x, base - 16), score, "ink")
    y = base - size[1] * r
    f.segment((1, y), (1 + size[0], y), "ink", width=1.4, dashed=True)
    f.note((size[0] - 6, y - 10), W["whole"].format(n["two"]["score"]), "ink", anchor="end")
    return f


# ---- checkpoints 3 and 4: the scores, as given

def _scores(columns, lang):
    W = WORDS[lang]
    left, top, cell = 130, 30, (150, 36)
    f = canvas(left + len(columns) * cell[0] + 6, top + 2 * cell[1] + 6)
    f.matrix([[f"{numbers[k]}%" for _, numbers, _ in columns] for k in (0, 1)], at=(left, top), cell=cell, brackets=False)
    for k, name in enumerate(("leaked questions", "clean questions")):
        f.note((left - 12, top + (k + 0.5) * cell[1]), W[name], "ink", anchor="end")
    for k, (name, _, color) in enumerate(columns):
        f.note((left + (k + 0.5) * cell[0], 14), W["gets right"].format(name), color)
    return f


def scores_of_b(p, lang="en"):
    return _scores([("B", (p["b_leaked"], p["b_clean"]), "orange")], lang)


def scores_of_both(p, lang="en"):
    n = show(p, lang)
    return _scores([("A", (n["a_leaked"], n["a_clean"]), "blue"), ("B", (p["b_leaked"], p["b_clean"]), "orange")], lang)


def sorted_twice(p, lang="en"):
    """After checkpoint 3: all questions in one box, twice. The purple area, the leaked questions, is the same in both."""
    W = WORDS[lang]
    n, size = show(p, lang)["three"], (285, 190)
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    s = a * h + (1 - a) * c
    good, bad = a * h / s, a * (1 - h) / (1 - s)
    left = cases([(a, W["leaked"], [(h, W["right"], "purple"), (1 - h, W["wrong"], "purple")]),
                  (1 - a, W["clean"], [(c, W["right"], None), (1 - c, W["wrong"], None)])], size)
    right = cases([(s, W["B right"], [(good, "", "purple"), (1 - good, "", None)]), (1 - s, W["B wrong"], [(bad, "", "purple"), (1 - bad, "", None)])], size)
    base = 24 + size[1]
    y = base - size[1] * a
    right.segment((1, y), (1 + size[0], y), "ink", width=1.4, dashed=True)
    right.note((1 + size[0] * (1 + s) / 2, y - 10), W["before"].format(n["a"]), "ink")
    for x, high, text in ((s / 2, good, n["good_shown"]), ((1 + s) / 2, bad, n["bad_shown"])):
        right.note((1 + size[0] * x, base - size[1] * high - 9), text, "purple")
    return row(left, right, gap=44, between="→", captions=[W["by question"], W["by answer"]])


def b_where_a_is_right(p, lang="en"):
    """After checkpoint 4: B keeps its two scores, and only the widths of the groups change where A is right."""
    W = WORDS[lang]
    n = show(p, lang)
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    after = p["right_leaked"] / p["right"]
    box = lambda share, color: cases([(share, W["leaked"], [(h, "", color), (1 - h, "", None)]),
                                      (1 - share, W["clean"], [(c, "", color), (1 - c, "", None)])], size=(285, 180))
    return row(box(a, "orange"), box(after, "green"), gap=44, between="→",
               captions=[W["on all"].format(n["four"]["s"]), W["on A"].format(n["four"]["second_shown"])])


# ---- numbers for the pages

def _dec(v) -> str:
    """An exact decimal, with two digits after the point at least."""
    v, digits = Fraction(v), 2
    while (v * 10**digits).denominator > 1:
        digits += 1
        assert digits <= 8, v
    return f"{float(v):.{digits}f}"


def _round(v) -> str:
    """Four digits after the point, a half upwards; fewer when the value is exact with fewer."""
    v = Fraction(v)
    if (10000 * v).denominator == 1:
        return _dec(v)
    return f"{float(Fraction(int(v * 10000 + Fraction(1, 2)), 10000)):.4f}"


def _is(v) -> str:
    """What follows a fraction in a formula: its decimal, after "=" when that is exact and "\\approx" when it is rounded."""
    return ("= " if (10000 * Fraction(v)).denominator == 1 else r"\approx ") + _round(v)


def _shown(v) -> str:
    """The same for a figure: 0.715, or ≈ 0.6961."""
    return ("" if (10000 * Fraction(v)).denominator == 1 else "≈ ") + _round(v)


def show(p, lang="en"):
    F = Fraction
    n, percent = p["n"], p["mode"] == "percent"
    a, m = F(p["leaked"], n), F(p["after_clean"], 100)
    given = lambda v: _dec(F(v, n)) if percent else str(v)      # a number of the test as the makers wrote it: a share or a count
    marked = p["leaked"] + p["hard"] - p["hard_leaked"]
    none = (1 - a) * (1 - m)
    one = {
        "leaked": given(p["leaked"]), "hard": given(p["hard"]), "both": given(p["hard_leaked"]), "marked": given(marked), "all": "1" if percent else str(n),
        "rest": given(n - marked), "neither": _dec(F(n - marked, n)), "twice": _dec(1 - F(p["leaked"] + p["hard"], n)),
        "a": _dec(a), "not_a": _dec(1 - a), "not_m": _dec(1 - m), "none": _dec(none), "some": _dec(1 - none), "some_pct": _pct(1 - none, lang, 1), "a_pct": _pct(a, lang),
    }
    r, off_right = F(p["right"], n), p["right"] - p["right_leaked"]
    on, off = F(p["right_leaked"], p["leaked"]), F(off_right, n - p["leaked"])
    two = {
        "right": given(p["right"]), "leaked": given(p["leaked"]), "both": given(p["right_leaked"]), "all": one["all"],
        "off_right": given(off_right), "not_leaked": given(n - p["leaked"]), "on": _dec(on), "off": _dec(off), "score": _dec(r), "share": _dec(F(off_right, n)),
    }
    h, c = F(p["b_leaked"], 100), F(p["b_clean"], 100)
    s = a * h + (1 - a) * c
    good, bad = a * h / s, a * (1 - h) / (1 - s)
    three = {
        "a": _dec(a), "not_a": _dec(1 - a), "h": _dec(h), "c": _dec(c), "not_h": _dec(1 - h), "not_c": _dec(1 - c),
        "right_leaked": _dec(a * h), "right": _dec(s), "wrong_leaked": _dec(a * (1 - h)), "wrong": _dec(1 - s),
        "good_is": _is(good), "good_shown": _shown(good), "bad_is": _is(bad), "bad_shown": _shown(bad),
    }
    both = a * on * h + (1 - a) * off * c
    second = both / r
    four = {
        "path_leaked": _dec(a * on * h), "path_clean": _dec((1 - a) * off * c), "both": _dec(both), "r": _dec(r), "s": _dec(s),
        "second_is": _is(second), "second_shown": _shown(second), "slip_is": _is(r * s), "leak_is": _is(F(p["right_leaked"], p["right"])),
    }
    return {"one": one, "two": two, "three": three, "four": four, "a_leaked": int(100 * on), "a_clean": int(100 * off)}


def _pct(v, lang="en", most: int = 4) -> str:
    """A share in percent, exact, or after "about" when it has more than `most` digits after the point."""
    v, digits = 100 * Fraction(v), 0
    if (v * 10**most).denominator > 1:
        return WORDS[lang]["about"].format(f"{float(Fraction(int(v * 10**most + Fraction(1, 2)), 10**most)):.{most}f}%")
    while (v * 10**digits).denominator > 1:
        digits += 1
        assert digits <= 4, v
    return f"{float(v):.{digits}f}%"
