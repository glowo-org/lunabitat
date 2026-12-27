"""Figures of better-twice-worse-together (D-020).

One colour for one role on every page: A is blue, B is orange, green is a result, gray a guide. The briefs show the
givens as tables of numbers. The boxes, where the area says how many pages were right, stand on the after pages: there a
column is as wide as its kind of page is frequent, and as high as the share that the program got right. From one page to
the next only the widths change.

`show(p)` gives the pages the sums that they write out, and holds the pages to what they claim: that the report names
B on the table after checkpoint 1 and on the tests of checkpoint 3, and A at the office. `verify` draws every variant,
so a variant on which a sentence were false would stop it.
"""
import math
from fractions import Fraction

from draw import Graph, canvas, cases, decimal, equals, row

WORDS = {
    "en": {
        "printed page": "a printed page", "handwritten page": "a handwritten page", "report": "the report",
        "overall": "overall share",
        "printed": "printed", "handwritten": "handwritten", "right": "right", "seen": "seen",
        "row": "{}, {} pages", "report adds": "the report: overall share of {}",
        "right on": "right on", "printed pages": "printed pages", "handwritten pages": "handwritten pages", "in its test": "its test:",
        "mix": "handwritten pages", "overall share": "overall share", "in the report": "the report:", "not yet": "?",
        "all right": "{}: {}% of its pages right", "names A": "the report names A", "names B": "the report names B",
        "mix of A": "mix of the test of A", "of A": "overall share of A", "of B": "overall share of B",
    },
    "vi": {
        "printed page": "một trang in", "handwritten page": "một trang viết tay", "report": "bản báo cáo",
        "overall": "tỉ lệ đúng chung",
        "printed": "trang in", "handwritten": "trang viết tay", "right": "đúng", "seen": "đã thử",
        "row": "{}, {}", "report adds": "bản báo cáo: tỉ lệ đúng chung của {}",
        "right on": "tỉ lệ đúng trên", "printed pages": "trang in", "handwritten pages": "trang viết tay", "in its test": "phép thử của nó:",
        "mix": "phần trang viết tay", "overall share": "tỉ lệ đúng chung", "in the report": "bản báo cáo:", "not yet": "?",
        "all right": "{}: đúng {}% số trang", "names A": "bản báo cáo chọn A", "names B": "bản báo cáo chọn B",
        "mix of A": "phần trang viết tay trong phép thử của A", "of A": "tỉ lệ đúng chung của A", "of B": "tỉ lệ đúng chung của B",
    },
}
DEMO = 20, 180            # the table after checkpoint 1: pages of the rarer and of the more frequent kind
ONE = 71, 78              # the report on the overview, in percent; variants.py keeps these from being anybody's numbers


# ---- the overview

def _sheet(f, x, y, wide, high):
    f.polygon([(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)], "gray", opacity=0.03, width=1.2)


def _printed(f, x, y):
    """Lines of print: words as straight, even strokes."""
    for k, words in enumerate(((16, 9, 22, 13), (10, 20, 14, 18), (24, 12, 9, 16), (13, 17, 21, 10), (19, 8, 15))):
        at = x + 12
        for w in words:
            f.segment((at, y + 18 + 15 * k), (at + w, y + 18 + 15 * k), "ink", width=3.2)
            at += w + 6


def _written(f, x, y):
    """Lines of handwriting: words as rows of loops, a tall one now and then."""
    for k, words in enumerate(((4, 3, 5), (3, 5, 4), (5, 4, 2), (3, 4, 5), (4, 3))):
        at = x + 12
        for n, loops in enumerate(words):
            base, line = y + 18 + 15 * k + 1.2 * math.sin(3 * k + 2 * n), []
            for t in range(12 * loops + 1):
                turn = math.pi / 6 * t
                tall = 5.5 if (t // 12 + k + 2 * n) % 4 == 0 else 3
                rise = tall * (1 - math.cos(turn))
                line.append((at + 5.4 * t / 12 - 2 * math.sin(turn) + 0.25 * rise, base + 3 - rise))
            f.curve(line, color="ink", width=1.1)
            at += 5.4 * loops + 9


def one_number(p, lang="en"):
    """The two kinds of pages, and a report with one number for each program."""
    W = WORDS[lang]
    f = canvas(620, 136)
    wide, high = 112, 96
    for x, draw_it, name in ((4, _printed, "printed page"), (150, _written, "handwritten page")):
        _sheet(f, x, 4, wide, high)
        draw_it(f, x, 4)
        f.note((x + wide / 2, high + 22), W[name], "ink")
    left, top, length = 330, 18, 170      # the length of a whole
    for k, (name, share, color) in enumerate((("A", ONE[0], "blue"), ("B", ONE[1], "orange"))):
        y = top + 40 * k
        f.note((left - 14, y + 12), name, "ink")
        f.polygon([(left, y), (left + length, y), (left + length, y + 24), (left, y + 24)], "gray", opacity=0, width=1)
        f.polygon([(left, y), (left + length * share / 100, y), (left + length * share / 100, y + 24), (left, y + 24)], color, opacity=0.3, width=1)
        f.note((left + length * share / 200, y + 12), f"{share}%", "ink")
    f.note((left + length + 8, top + 52), W["names B"], "green", anchor="start")
    f.note((left + length / 2, high + 22), f"{W['report']}: {W['overall']}", "ink")
    return f


# ---- the tables of the briefs

def empty_table(p, lang="en"):
    """Checkpoint 1: the four rows of the form, and what the report does with them."""
    W = WORDS[lang]
    left, top, cell = 150, 26, (74, 34)
    f = canvas(left + 2 * cell[0] + 236, top + 4 * cell[1] + 8)
    x0, y0, x1, y1 = f.matrix([["?", "?"]] * 4, at=(left, top), cell=cell, brackets=False, rows={0: "blue", 1: "blue", 2: "orange", 3: "orange"})
    for j, name in enumerate(("right", "seen")):
        f.note((left + (j + 0.5) * cell[0], 12), W[name], "ink")
    for i in range(4):
        f.note((left - 12, top + (i + 0.5) * cell[1]), W["row"].format("AB"[i // 2], W[("printed", "handwritten")[i % 2]]), "ink", anchor="end")
    for k, color in enumerate(("blue", "orange")):
        a, b = y0 + 2 * k * cell[1] + 7, y0 + (2 * k + 2) * cell[1] - 7
        x = x1 + 10
        for q, r in (((x, a), (x + 8, a)), ((x + 8, a), (x + 8, b)), ((x, b), (x + 8, b))):
            f.segment(q, r, color, width=1.6)
        f.note((x + 18, (a + b) / 2), W["report adds"].format("AB"[k]), "ink", anchor="start")
    return f


def _given(columns):
    """The two programs as a table: columns are (two lines of a head, entry of A, entry of B)."""
    left, top, cell = 34, 42, (124, 36)
    f = canvas(left + len(columns) * cell[0] + 6, top + 2 * cell[1] + 6)
    f.matrix([[c[1 + i] for c in columns] for i in range(2)], at=(left, top), cell=cell, brackets=False, rows={0: "blue", 1: "orange"})
    for i in range(2):
        f.note((left - 14, top + (i + 0.5) * cell[1]), "AB"[i], "ink")
    for j, (head, *_) in enumerate(columns):
        for k, words in enumerate(head):
            f.note((left + (j + 0.5) * cell[0], 11 + 16 * k), words, "gray" if k == 0 else "ink")
    return f


def _shares(p, W):
    return [((W["right on"], W[f"{kind} pages"]), f"{p['A'][k]}%", f"{p['B'][k]}%") for k, kind in enumerate(("printed", "handwritten"))]


def before_the_test(p, lang="en"):
    """Checkpoint 2: the four shares, and the test of B; the test of A is what is asked."""
    W = WORDS[lang]
    return _given([*_shares(p, W), ((W["in its test"], W["mix"]), W["not yet"], f"{p['b_hand']}%")])


def the_report(p, lang="en"):
    """Checkpoint 3: both tests, and what the report made of them."""
    W = WORDS[lang]
    s = show(p)["three"]
    return _given([*_shares(p, W), ((W["in its test"], W["mix"]), f"{p['a_hand']}%", f"{p['b_hand']}%"),
                      ((W["in the report"], W["overall share"]), f"{s['told_a_pct']}%", f"{s['told_b_pct']}%")])


# ---- the after pages: a test as a box

def _box(shares, hand: Fraction, color: str, W):
    """All the pages of a test: a column for each kind, as wide as its part of the pages, coloured where they are right."""
    return cases([(part, W[kind], [(Fraction(s, 100), f"{s}%", color), (1 - Fraction(s, 100), "", None)])
                  for part, kind, s in ((1 - hand, "printed", shares[0]), (hand, "handwritten", shares[1]))], (290, 170))


def fooled(p, lang="en"):
    """After checkpoint 1: a table on which the report names B."""
    W = WORDS[lang]
    s, hand = show(p)["one"], Fraction(DEMO[1], sum(DEMO))
    return row(_box(p["A"], hand, "blue", W), _box(p["B"], 1 - hand, "orange", W), gap=30,
               captions=[W["all right"].format("A", s["a_pct"]), W["all right"].format("B", s["b_pct"])])


def overall_by_mix(p, lang="en"):
    """After checkpoint 2: the overall share of A for every mix of its test, and that of B, which stays."""
    W = WORDS[lang]
    a1, a2 = (Fraction(v, 100) for v in p["A"])
    n = _numbers(p)
    low = 0.4 if min(a2, n["s"]) >= Fraction(1, 2) else 0.2      # room under the lines for what the report says there
    f = Graph((0, 1), (low, 1), size=(440, 220), names=(W["mix of A"], W["overall"]), xticks=(0, 0.25, 0.5, 0.75, 1),
              yticks=[t for t in (0.2, 0.4, 0.6, 0.8, 1) if t >= low])
    m, s = float(n["mix"]), float(n["s"])
    f.segment((m, low), (m, s), "green", width=1.2, dashed=True)
    f.segment((0, s), (1, s), "orange", width=2)
    f.segment((0, float(a1)), (1, float(a2)), "blue", width=2)
    f.point((m, s), color="green", r=4.5)
    f.note((m / 2, low), W["names A"], "blue", offset=(0, -12))
    f.note(((1 + m) / 2, low), W["names B"], "orange", offset=(0, -12))
    return f.end_names([(float(a2), "blue", W["of A"]), (s, "orange", W["of B"])])


def same_widths(p, lang="en"):
    """After checkpoint 3: a day of the office, once for each program."""
    W = WORDS[lang]
    s, hand = show(p)["three"], Fraction(p["office"][1], sum(p["office"]))
    return row(_box(p["A"], hand, "blue", W), _box(p["B"], hand, "orange", W), gap=30,
               captions=[W["all right"].format("A", s["fair_a_pct"]), W["all right"].format("B", s["fair_b_pct"])])


# ---- numbers for the pages

def _over(shares, hand: Fraction) -> Fraction:
    return (1 - hand) * Fraction(shares[0], 100) + hand * Fraction(shares[1], 100)


def _numbers(p) -> dict:
    s = _over(p["B"], Fraction(p["b_hand"], 100))
    return {"s": s, "mix": (Fraction(p["A"][0], 100) - s) / Fraction(p["A"][0] - p["A"][1], 100)}


def _frac(v: Fraction) -> str:
    return rf"\frac{{{v.numerator}}}{{{v.denominator}}}"


def show(p) -> dict:
    F = Fraction
    A, B = ([F(v, 100) for v in p[k]] for k in "AB")
    few, many = DEMO
    # one table that fools the report: A gets mostly the kind that is harder for both, B mostly the other
    a_right, b_right = (few * A[0], many * A[1]), (many * B[0], few * B[1])
    a, b = sum(a_right) / (few + many), sum(b_right) / (few + many)
    assert all(v.denominator == 1 for v in (*a_right, *b_right)) and a < b and A[0] > B[0] and A[1] > B[1]
    assert A[0] > A[1] and B[0] > B[1]              # "the harder kind for both"
    one = {
        "a1": decimal(A[0]), "a2": decimal(A[1]), "b1": decimal(B[0]), "b2": decimal(B[1]),
        "few": few, "many": many, "all": few + many, "light": decimal(F(few, few + many)), "heavy": decimal(F(many, few + many)),
        "a_right": [int(v) for v in a_right], "a": decimal(a), "b": decimal(b), "a_pct": decimal(100 * a), "b_pct": decimal(100 * b),
    }
    n, h = _numbers(p), F(p["b_hand"], 100)
    drop, fall = A[0] - A[1], A[0] - n["s"]
    assert A[1] < n["s"] < A[0] and n["mix"] > h    # only print: the report names A; only handwriting: B
    two = {
        "h": decimal(h), "not_h": decimal(1 - h), "s": decimal(n["s"]), "drop": decimal(drop), "fall": decimal(fall),
        "mix": _frac(n["mix"]), "mix_is": equals(n["mix"]), "other": str(1 - n["mix"]), "other_a": decimal(_over(p["A"], 1 - n["mix"])),
    }
    t, w = F(p["a_hand"], 100), F(p["office"][1], sum(p["office"]))
    told, fair = (_over(p["A"], t), n["s"]), (_over(p["A"], w), _over(p["B"], w))
    assert told[0] < told[1] and fair[0] > fair[1] and t > h
    three = {
        "all": sum(p["office"]), "w": decimal(w), "not_w": decimal(1 - w), "told_a": decimal(told[0]), "told_b": decimal(told[1]),
        "told_a_pct": decimal(100 * told[0]), "told_b_pct": decimal(100 * told[1]), "fair_a": decimal(fair[0]), "fair_b": decimal(fair[1]),
        "fair_a_pct": decimal(100 * fair[0]), "fair_b_pct": decimal(100 * fair[1]),
    }
    return {"one": one, "two": two, "three": three}
