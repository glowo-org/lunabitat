"""Figures of a-sheet-of-four (D-020).

A picture is a small poster: a sun over two hills, and the word below. One colour for one role on every page: green is
a good picture (its word is spelled correctly) and what is counted of them, gray a bad one, orange a picture that was
paid for and not needed. A picture that nobody has seen yet is an empty frame with a question mark. Briefs draw what is
given and what is counted; chances stand on the after pages.

`show(p, lang)` gives the pages the products and sums that they write out.
"""
from fractions import Fraction
from itertools import product
from math import comb

from draw import Graph, canvas, decimal, equals, rounded

WORDS = {"en": {
    "good": "good", "bad": "bad", "customer": "customer {}", "picture": "picture {}", "first": "the first good one?",
    "made": "pictures: {}", "n good": "{} good", "each": "chance", "share": "share of all customers",
    "which": "picture, and the probability that it is the first good one", "limit": "limit", "average": "pictures made on average",
    "four for": "four pictures, {} cents", "sheets": "whole sheets: {} · {} = {} cents",
    "singles": "one by one: {} · {} = {} cents",
}, "vi": {
    "good": "đạt", "bad": "hỏng", "customer": "khách {}", "picture": "ảnh thứ {}", "first": "ảnh đạt đầu tiên?",
    "made": "số ảnh: {}", "n good": "{} ảnh đạt", "each": "xác suất", "share": "tỉ lệ trong tất cả các khách",
    "which": "ảnh thứ mấy, và xác suất để đó là ảnh đạt đầu tiên", "limit": "giới hạn", "average": "số ảnh trung bình",
    "four for": "bốn ảnh, {} xu", "sheets": "mua cả tờ: {} · {} = {} xu",
    "singles": "mua từng ảnh: {} · {} = {} xu",
}}
# the word as it should be, and how the generator spells it when it goes wrong
SPELLED = {
    "HELLO": ["HELO", "HLELO", "HELLLO", "HELOL"],
    "COFFEE": ["COFEE", "COFFFE", "CFFOEE", "COFFE"],
    "SUMMER": ["SUMER", "SUMMRE", "SMUMER", "SUMMMR"],
    "GARDEN": ["GRADEN", "GARDN", "GARDDEN", "GAREDN"],
    "MUSIC": ["MUISC", "MUSC", "MUSIIC", "MSUIC"],
    "BAKERY": ["BAKREY", "BAKRY", "BAKKERY", "BEKARY"],
    "HOLIDAY": ["HOILDAY", "HOLDAY", "HOLIIDAY", "HOLIDYA"],
}
SKY, FAR, NEAR, SUN = "#e4ecf6", "#aebfd6", "#8aa0bf", "#f0b95a"


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- a picture

def _box(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def _poster(f, x, y, word, good, lang, w=92, h=70):
    """One picture from its top left corner: the drawing, the word, and below it whether the picture is good."""
    art = h - 24
    f.polygon(_box(x, y, w, h), "#ffffff", opacity=1, stroke=False)
    f.polygon(_box(x, y, w, art), SKY, opacity=1, stroke=False)
    f.polygon([(x, y + art), (x, y + 0.62 * art), (x + 0.3 * w, y + 0.36 * art), (x + 0.75 * w, y + art)], FAR, opacity=1, stroke=False)
    f.polygon([(x + 0.32 * w, y + art), (x + 0.72 * w, y + 0.5 * art), (x + w, y + 0.74 * art), (x + w, y + art)], NEAR, opacity=1, stroke=False)
    f.ellipse((x + 0.72 * w, y + 0.27 * art), (0.15 * art, 0), (0, 0.15 * art), SUN, opacity=1, width=0)
    f.label((x + w / 2, y + art + 12), word, "ink", upright=True)
    f.polygon(_box(x, y, w, h), "green" if good else "gray", opacity=0, width=2.6 if good else 1.2)
    f.note((x + w / 2, y + h + 12), _w(lang)["good" if good else "bad"], "green" if good else "gray")


def _unseen(f, x, y, w=92, h=70):
    """A picture that is not made yet."""
    f.polygon(_box(x, y, w, h), "gray", opacity=0.05, width=1.2, dashed=True)
    f.label((x + w / 2, y + h / 2), "?", "gray", upright=True)


def _tile(f, x, y, good, size=24, opacity=None):
    """A picture as a small square, where there are many."""
    f.polygon(_box(x, y, size, size), "green" if good else "gray", opacity=opacity or (0.6 if good else 0.12), width=1)


# ---- the overview

def two_customers(p, lang="en"):
    """The same word for two customers: the first picture is good, or only the fifth."""
    left, step, high = 84, 102, 98
    f = canvas(left + 5 * step, 2 * high)
    for row, bad in enumerate((0, 4)):
        y = 4 + row * high
        f.note((left - 14, y + 35), _w(lang)["customer"].format(row + 1), "ink", anchor="end")
        for k in range(bad + 1):
            _poster(f, left + k * step, y, "HELLO" if k == bad else SPELLED["HELLO"][k], k == bad, lang)
    return f


# ---- checkpoint 1: a sheet

SHEET = {1: (0, 1, 1, 0), 2: (1, 0, 1, 1), 3: (0, 0, 1, 0)}  # by k: another number of good ones than the one asked for


def _sheet_frame(f, x, y, w, h):
    f.polygon(_box(x, y, w, h), "ink", opacity=0.03, width=1.2)


def a_sheet(p, lang="en"):
    """A sheet for the variant's word, with another number of good pictures than the question asks about."""
    f = canvas(230, 206)
    _sheet_frame(f, 2, 2, 226, 202)
    bad = iter(SPELLED[p["word"]])
    for k, good in enumerate(SHEET[p["k"]]):
        _poster(f, 16 + (k % 2) * 106, 14 + (k // 2) * 96, p["word"] if good else next(bad), good, lang)
    return f


def sixteen(p, lang="en"):
    """After checkpoint 1: every sheet there is, in columns by the number of good pictures, and the chance of each column."""
    W, step, cell, tall = _w(lang), 104, 13, 34
    top = 8
    f = canvas(5 * step + 60, top + 6 * tall + 50)
    base = top + 6 * tall
    piles = [[s for s in sorted(product((1, 0), repeat=4), reverse=True) if sum(s) == g] for g in range(5)]
    c = Fraction(p["good"], p["of"])
    for g, pile in enumerate(piles):
        mid, asked = 60 + (g + 0.5) * step, g == p["k"]
        if asked:
            f.polygon(_box(mid - 46, base - len(pile) * tall - 5, 92, len(pile) * tall + 49), "green", opacity=0.07, width=1.2)
        for j, sheet in enumerate(pile):
            x, y = mid - cell, base - (j + 1) * tall + 4
            for i, good in enumerate(sheet):
                _tile(f, x + (i % 2) * cell, y + (i // 2) * cell, good, cell, None if asked or not good else 0.3)
        f.note((mid, base + 12), W["n good"].format(g), "ink")
        f.note((mid, base + 30), rounded(comb(4, g) * c**g * (1 - c) ** (4 - g), 3), "green" if asked else "gray")
    f.note((52, base + 30), W["each"], "gray", anchor="end")
    return f


# ---- checkpoint 2: one after the other

def one_by_one(p, lang="en"):
    """The pictures up to the n-th, none of them seen yet."""
    W, step, n = _w(lang), 124, p["n"]
    f = canvas(n * step + 40, 118)
    for k in range(n):
        x = 4 + k * step
        f.note((x + 46, 10), W["picture"].format(k + 1), "ink")
        _unseen(f, x, 24)
        if k + 1 < n:
            f.arrow((x + 97, 59), (x + 119, 59), "gray", width=1.6)
    f.note((4 + (n - 1) * step + 46, 108), W["first"], "green")
    return f


def still_waiting(p, lang="en"):
    """After checkpoint 2: each picture as a column, as high as the share of customers who need it; green, those for whom
    it is the first good one."""
    c, last = Fraction(p["good"], p["of"]), 6
    ticks = [(k, str(k)) for k in range(1, last + 1)]
    f = Graph((0.4, last + 0.6), (0, 1), (430, 180), names=("", _w(lang)["share"]), yticks=(0, 0.5, 1))
    f.height += 58
    for k, name in ticks:
        need, asked = float((1 - c) ** (k - 1)), k == p["n"]
        good = need * float(c)
        f.polygon([(k - 0.36, good), (k + 0.36, good), (k + 0.36, need), (k - 0.36, need)], "gray", opacity=0.15, width=1)
        f.polygon([(k - 0.36, 0), (k + 0.36, 0), (k + 0.36, good), (k - 0.36, good)], "green", opacity=0.75 if asked else 0.35, width=1)
        f.note((k, 0), name, "ink", offset=(0, 13))
        f.note((k, 0), rounded(c * (1 - c) ** (k - 1), 3), "green" if asked else "gray", offset=(0, 30))
        if asked:
            f.polygon(_box(k - 0.37, -0.21, 0.74, 0.18), "green", opacity=0.07, width=1.2)
    f.note((last / 2 + 0.5, 0), _w(lang)["which"], "ink", offset=(0, 52))
    return f


# ---- checkpoint 3: with a limit

# six customers by limit: how many pictures were made for each, and whether the last one was good
CUSTOMERS = {3: [(2, 1), (1, 1), (3, 0), (1, 1), (3, 1), (1, 1)], 4: [(1, 1), (3, 1), (1, 1), (4, 0), (1, 1), (4, 1)]}


def six_customers(p, lang="en"):
    """Six customers side by side: the pictures made for each, from the top down."""
    W, step, size, limit = _w(lang), 92, 30, p["limit"]
    f = canvas(6 * step, limit * (size + 5) + 50)
    for k, (made, found) in enumerate(CUSTOMERS[limit]):
        mid = (k + 0.5) * step
        f.note((mid, 10), W["customer"].format(k + 1), "ink")
        for j in range(made):
            _tile(f, mid - size / 2, 24 + j * (size + 5), found and j == made - 1, size)
        f.note((mid, 24 + limit * (size + 5) + 12), W["made"].format(made), "ink")
    return f


def _average(c, limit):
    return sum((k * (1 - c) ** (k - 1) * c for k in range(1, limit)), Fraction(0)) + limit * (1 - c) ** (limit - 1)


def growing_limit(p, lang="en"):
    """After checkpoint 3: the average for every limit up to 20, and the number on which it settles."""
    c, last = Fraction(p["good"], p["of"]), 20
    top = float(1 / c) * 1.18
    ticks = range(0, int(top) + 1)
    f = Graph((0, last + 0.5), (0, top), (430, 180), names=(_w(lang)["limit"], _w(lang)["average"]), xticks=(1, 5, 10, 15, 20), yticks=ticks)
    f.segment((0, 1 / c), (last + 0.5, 1 / c), "green", width=1.6, dashed=True)
    f.end_names([(float(1 / c), "green", f"1/{decimal(c)}")])
    for k in range(1, last + 1):
        own = k == p["limit"]
        f.point((k, _average(c, k)), color="ink" if own else "gray", r=5 if own else 3.2)
    return f


def cut_row(p, lang="en"):
    """After checkpoint 3: as many pictures as the shop has counted, in one row, cut after every good one."""
    good, of = p["good"], p["of"]
    pieces = _pieces(good, of)
    size, gap = 18, 9
    f = canvas(of * size + (good - 1) * gap + 4, size + 4)
    x = 2
    for made in pieces:
        for j in range(made):
            _tile(f, x, 2, j == made - 1, size)
            x += size
        x += gap
    return f


def _pieces(good, of):
    """`good` lengths of `of` pictures together, uneven as chance makes them, the same on every machine."""
    pieces = [1] * good
    for k in range(of - good):
        pieces[k * k % good] += 1
    return pieces


# ---- checkpoint 4: whole sheets

def a_priced_sheet(p, lang="en"):
    """A sheet that nobody has seen yet, and its price."""
    f = canvas(230, 200)
    _sheet_frame(f, 2, 2, 226, 168)
    for k in range(4):
        _unseen(f, 16 + (k % 2) * 106, 12 + (k // 2) * 78)
    f.note((115, 186), _w(lang)["four for"].format(p["price"]), "ink")
    return f


BOUGHT = (0, 0, 0, 0, 0, 1, 0, 1)  # two sheets; the first good picture is the sixth


def sheets_and_singles(p, lang="en"):
    """After checkpoint 4: the same pictures bought by the sheet and one by one; orange, what comes after the first good one."""
    W, size, left = _w(lang), 40, 8
    step, first = size + 8, BOUGHT.index(1)
    f = canvas(8 * step + 200 + 34, 142)
    at = lambda k: left + 8 + k * step + (k // 4) * 18
    for s in range(2):
        _sheet_frame(f, at(4 * s) - 7, 5, 4 * step + 6, size + 14)
    for k, good in enumerate(BOUGHT):
        extra = k > first
        f.polygon(_box(at(k), 12, size, size), "orange" if extra else "green" if good else "gray",
                  opacity=0.25 if extra else 0.6 if good else 0.12, width=1)
        if k <= first:
            _tile(f, at(k), 90, good, size)
    x = at(7) + step + 12
    single = p["price"] // 4
    f.note((x, 32), W["sheets"].format(2, p["price"], 2 * p["price"]), "ink", anchor="start")
    f.note((x, 110), W["singles"].format(first + 1, single, (first + 1) * single), "ink", anchor="start")
    return f


# ---- numbers for the pages

def _power(v: str, e: int) -> str:
    return v if e == 1 else f"{v}^{e}"


def show(p, lang="en"):
    c = Fraction(p["good"], p["of"])
    q, k, n, limit, price = 1 - c, p["k"], p["n"], p["limit"], p["price"]
    dc, dq = decimal(c), decimal(q)
    ways = comb(4, k)
    one = c**k * q ** (4 - k)
    chances = [q ** (j - 1) * c for j in range(1, limit)] + [q ** (limit - 1)]
    average = _average(c, limit)
    some = 1 - q**4
    return {"show": {
        "c": dc, "q": dq,
        # after 1
        "ways": ways, "along": r" \cdot ".join([dc] * k + [dq] * (4 - k)), "short": rf"{_power(dc, k)} \cdot {_power(dq, 4 - k)}",
        "one": decimal(one), "sheet": decimal(ways * one),
        # after 2
        "path": r" \cdot ".join([dq] * (n - 1) + [dc]), "first": decimal(q ** (n - 1) * c), "need": decimal(q ** (n - 1)),
        # after 3
        "chances": [decimal(v) for v in chances],
        "products": [r" \cdot ".join([f"{dq}^{j}" if j > 1 else dq] * (j > 0) + [dc] * (j < limit - 1)) for j in range(limit)],
        "sum": " + ".join(rf"{j} \cdot {decimal(v)}" for j, v in enumerate(chances, 1)), "average": decimal(average),
        "last_good": decimal(q ** (limit - 1) * c), "without_sum": decimal(1 - q**limit),
        "at": [rounded(_average(c, j)) for j in (5, 10, 20)], "wait": equals(1 / c, 4),
        # after 4
        "some_is": equals(some), "sheets": rounded(1 / some), "cost_is": equals(price / some),
        "single": price // 4, "singles": equals(price / (4 * c), 4),
        "six": sum(m for m, _ in CUSTOMERS[limit]),
    }}
