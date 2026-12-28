"""Figures of what-the-mask-leaves (D-020).

A text is a row of boxes, one for each word. One colour for one role on every page: blue is a hidden word, white a word
that can be seen, and green a word that is counted: on the pages of checkpoint 1 a hidden word without a clue, on the
page after checkpoint 2 the first word of a gap. Briefs draw examples of other lengths, or masks without a count;
chances and counts stand on the after pages.

`show(p, lang)` gives the pages the products and sums that they write out.
"""
import random
from fractions import Fraction
from functools import cache

from draw import Graph, canvas, decimal

WORDS = {"en": {
    "easy": "She opened the door and walked through the rain without an umbrella",
    "hard": "After lunch my brother went to the kitchen because of the noise",
    "dog": "The small dog ran after the red ball again",
    "gap": "gap {}", "text": "text {}", "count": "count", "gaps": "gaps",
    "light": "light", "heavy": "heavy",
    "about": "about",
    "x": "chance of each word to be hidden", "y": "gaps in a text, on average",
    "side": 36,  # half the room for the counts on the right of a table
}, "vi": {
    "gap": "khoảng trống {}", "text": "đoạn {}", "count": "tổng", "gaps": "khoảng trống",
    "light": "nhẹ", "heavy": "nặng",
    "about": "chừng",
    "x": "xác suất để mỗi từ bị che", "y": "số khoảng trống trung bình trong một đoạn văn",
    "side": 46,
}}
# the example texts are what the model fills in, so they stay English
WORDS["vi"] = {**WORDS["en"], **WORDS["vi"]}
EASY, HARD = (1, 5, 7, 10), (4, 5, 6, 7)      # hidden words of the two texts on the overview, counted from 0
DOG = (1, 1, 0, 0, 1, 1, 1, 0, 1)             # the mask of the example on two briefs
TEXTS = 10                                    # rows of the table after checkpoint 1


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


def _box(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


# ---- a text and its mask

def _without_clue(mask, k) -> bool:
    return bool(mask[k] and all(mask[j] for j in (k - 1, k + 1) if 0 <= j < len(mask)))


def _first_of_gap(mask, k) -> bool:
    return bool(mask[k] and (k == 0 or not mask[k - 1]))


def _gaps(mask) -> list[tuple[int, int]]:
    """First and last word of every run of hidden words."""
    out = []
    for k, hidden in enumerate(mask):
        if hidden and (k == 0 or not mask[k - 1]):
            out.append((k, k))
        elif hidden:
            out[-1] = (out[-1][0], k)
    return out


def _cell(f, x, y, w, h, hidden, counted=False):
    f.polygon(_box(x, y, w, h), "green" if counted else "blue" if hidden else "gray", width=1.1,
              opacity=0.6 if counted else 0.3 if hidden else 0)


def _sentence(f, y, text, mask, counted=lambda k: False, x=2, hidden_wide=48):
    """The words of a text in their boxes; a hidden one is an empty blue box, always equally wide. Returns their edges."""
    edges = []
    for k, word in enumerate(text.split()):
        wide = hidden_wide if mask[k] else 7.4 * len(word) + 14
        _cell(f, x, y, wide, 32, mask[k], counted(k))
        if not mask[k]:
            f.note((x + wide / 2, y + 16), word, "ink")
        edges.append((x, x + wide))
        x += wide + 4
    return edges


def two_texts(p, lang="en"):
    """The overview: as many hidden words in both texts, scattered or all in a row."""
    W, f = _w(lang), canvas(700, 92)
    ends = []
    for y, name, hidden in ((2, "easy", EASY), (56, "hard", HARD)):
        words = W[name].split()
        ends.append(_sentence(f, y, W[name], [int(k in hidden) for k in range(len(words))])[-1][1])
    f.width = max(ends) + 2
    return f


def no_clue(p, lang="en"):
    """Brief 1: the example; green, the hidden words without a clue."""
    f = canvas(480, 36)
    f.width = _sentence(f, 2, _w(lang)["dog"], DOG, lambda k: _without_clue(DOG, k))[-1][1] + 2
    return f


def numbered_gaps(p, lang="en"):
    """Brief 2: the same example, its gaps numbered."""
    W, f = _w(lang), canvas(480, 66)
    edges = _sentence(f, 2, W["dog"], DOG)
    f.width = edges[-1][1] + 2
    for n, (a, b) in enumerate(_gaps(DOG), 1):
        left, right = edges[a][0], edges[b][1]
        f.segment((left, 42), (right, 42), "ink", width=1.6)
        for x in (left, right):
            f.segment((x, 38), (x, 42), "ink", width=1.6)
        name, middle = W["gap"].format(n), (left + right) / 2
        f.note((middle, 55), name, "ink")
        f.width = max(f.width, middle + 3.6 * len(name))  # a long name under a single word at the end
    return f


# ---- texts from the variant's program

@cache
def _masks(n, chance, count=TEXTS):
    """Masks as the variant's program makes them, the same on every machine: of the seeds in their order, the first one
    whose two counts are not far from the averages, so that the table has something to count."""
    c = chance / 100
    wanted = count * (2 * c**2 + (n - 2) * c**3), count * (c + (n - 1) * c * (1 - c))
    for seed in range(1000):
        draw = random.Random(1000 * n + seed).random
        masks = [[int(draw() < c) for _ in range(n)] for _ in range(count)]
        counts = sum(_without_clue(m, k) for m in masks for k in range(n)), sum(len(_gaps(m)) for m in masks)
        if all(abs(a - b) < 0.3 * b for a, b in zip(counts, wanted)):
            return masks
    raise ValueError("no seed gives a usual table")


def _table(p, masks, counted, name, totals, lang):
    """Texts below each other, green what is counted; the counts of the rows, and with `totals` of the columns too."""
    W, size, left, top = _w(lang), 25, 56, 22
    n, side = p["words"], W["side"]
    f = canvas(left + n * size + 2 * side - 2, top + len(masks) * (size + 3) + (28 if totals else 2))
    f.note((left + n * size + side, 10), name, "ink")
    for r, mask in enumerate(masks):
        y = top + r * (size + 3)
        f.note((left - 10, y + size / 2), W["text"].format(r + 1), "ink", anchor="end")
        for k in range(n):
            _cell(f, left + k * size, y, size, size, mask[k], counted(mask, k))
        f.note((left + n * size + side, y + size / 2), str(sum(counted(mask, k) for k in range(n))), "green")
    if totals:
        y = top + len(masks) * (size + 3) + 12
        f.note((left - 10, y), name, "ink", anchor="end")
        columns = [sum(counted(m, k) for m in masks) for k in range(n)]
        for k, c in enumerate(columns):
            f.note((left + (k + 0.5) * size, y), str(c), "green")
        f.note((left + n * size + side, y), str(sum(columns)), "ink")
    return f


def rows_and_columns(p, lang="en"):
    """After checkpoint 1: ten texts, their hidden words without a clue counted by rows and by columns."""
    return _table(p, _masks(p["words"], p["chance"]), _without_clue, _w(lang)["count"], True, lang)


def first_words(p, lang="en"):
    """After checkpoint 2: the first four of these texts; green, the first word of every gap."""
    return _table(p, _masks(p["words"], p["chance"])[:4], _first_of_gap, _w(lang)["gaps"], False, lang)


def _two(p):
    light, heavy = sorted((p["chance"], p["other"]))
    return light, heavy, Fraction(p["light_share"], 100)


def two_kinds(p, lang="en"):
    """Brief 3: one text with a light mask and one with a heavy mask."""
    W, size, left = _w(lang), 25, 56
    n, (light, heavy, _) = p["words"], _two(p)
    f = canvas(left + n * size + 2, 72)
    for r, (name, chance) in enumerate((("light", light), ("heavy", heavy))):
        y = 2 + r * 42
        mask = _typical(n, chance)
        f.note((left - 10, y + size / 2), W[name], "ink", anchor="end")
        for k in range(n):
            _cell(f, left + k * size, y, size, size, mask[k])
    return f


def _typical(n, chance):
    """A mask that hides as many words as this chance does on average, rounded; which ones is drawn."""
    order = list(range(n))
    random.Random(7 * n + chance).shuffle(order)
    hidden = set(order[:max(1, round(n * chance / 100))])
    return [int(k in hidden) for k in range(n)]


def curve(p, lang="en"):
    """After checkpoint 3: the average number of gaps for every chance. The two kinds of masks (ink), the answer on the
    straight line between them (green), and what the average chance gives (orange)."""
    W, n, (light, heavy, share) = _w(lang), p["words"], _two(p)
    gaps = lambda c: float(c) + (n - 1) * float(c) * (1 - float(c))
    a, b = light / 100, heavy / 100
    middle = float(share) * a + (1 - float(share)) * b
    answer = float(share) * gaps(a) + (1 - float(share)) * gaps(b)
    top = int(max(gaps(k / 100) for k in range(101))) + 1
    f = Graph((0, 1), (0, top), (430, 230), names=(W["x"], W["y"]), xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=range(top + 1))
    f.curve(gaps, 0, 1, "blue")
    f.segment((a, gaps(a)), (b, gaps(b)), "gray", width=1.6)
    f.segment((middle, 0), (middle, gaps(middle)), "gray", width=1.2, dashed=True)
    for c, name, side in ((a, "light", -1), (b, "heavy", 1)):
        f.point((c, gaps(c)), color="ink", r=4.5)
        f.note((c, gaps(c)), W[name], "ink", offset=(9 * side, -9), anchor="end" if side < 0 else "start")
    f.point((middle, answer), color="green", r=5)
    f.point((middle, gaps(middle)), color="orange", r=5)
    return f


# ---- numbers for the pages

def _long(value, lang):
    """The average length of a gap; a value with more than two digits is rounded, and the page says so."""
    short = round(value, 2)
    return decimal(short) if short == value else f"{_w(lang)['about']} {decimal(short)}"


def show(p, lang="en"):
    n, c = p["words"], Fraction(p["chance"], 100)
    q, inner = 1 - c, n - 2
    dc, dq = decimal(c), decimal(q)
    gaps = lambda x: x + (n - 1) * x * (1 - x)
    masks = _masks(p["words"], p["chance"])
    light, heavy, share = _two(p)
    light, heavy = Fraction(light, 100), Fraction(heavy, 100)
    answer = share * gaps(light) + (1 - share) * gaps(heavy)
    middle = share * light + (1 - share) * heavy
    of = lambda x: rf"{decimal(x)} + {n - 1} \cdot {decimal(x)} \cdot {decimal(1 - x)} = {decimal(gaps(x))}"
    return {"show": {
        "c": dc, "q": dq, "n1": n - 1,
        # after 1
        "inner": inner, "end": decimal(c**2), "mid": decimal(c**3), "no_clue": decimal(2 * c**2 + inner * c**3),
        "all_mid": decimal(n * c**3), "hidden": decimal(n * c),
        "green": sum(_without_clue(m, k) for m in masks for k in range(n)), "texts": TEXTS,
        # after 2
        "start": decimal(c * q), "gaps": decimal(gaps(c)), "all_start": decimal(n * c * q),
        "gap_long": _long(n * c / gaps(c), lang),
        # brief and after 3
        "light": decimal(light), "heavy": decimal(heavy), "w": decimal(share), "v": decimal(1 - share),
        "of_light": of(light), "of_heavy": of(heavy), "g_light": decimal(gaps(light)), "g_heavy": decimal(gaps(heavy)),
        "answer": decimal(answer), "middle": decimal(middle), "of_middle": of(middle),
    }}
