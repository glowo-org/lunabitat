"""Figures of one-token-at-a-time (D-020).

A table of the model is drawn as lines: the word, its kind, its chance as a gray bar with the number at its end. One
colour for one role on every page: blue is the event a question asks about first (a kind of word: adjectives, or
nouns), orange the second one (the first letter), green what is counted, and gray everything else. Briefs draw the
tables as they are given; what is counted, kept or multiplied is drawn on the after pages.

`show(p, lang)` gives the pages the sums and fractions that they write out, and the words that change with the variant.
"""
from fractions import Fraction

from draw import canvas

WORDS = {
    "en": {
        "word": "next word", "kind": "kind", "chance": "chance", "first": "first word", "second": "second word, after “{}”",
        "adjective": "adjective", "noun": "noun", "other": "other", "not": "another word", "starts": "starts with {}",
        "whole": "your table", "cut": "crossed out", "scaled": "the words that are kept, in percent of what is left",
        "a adjective": "an adjective", "a noun": "a noun", "adjectives": "adjectives", "nouns": "nouns", "and": "and",
    },
    "vi": {
        "word": "từ tiếp theo", "kind": "từ loại", "chance": "khả năng", "first": "từ đầu tiên", "second": "từ thứ hai, sau “{}”",
        "adjective": "tính từ", "noun": "danh từ", "other": "loại khác", "not": "từ khác", "starts": "bắt đầu bằng {}",
        "whole": "bảng của bạn", "cut": "bị gạch bỏ", "scaled": "các từ được giữ lại, theo phần trăm của phần còn lại",
        "a adjective": "tính từ", "a noun": "danh từ", "adjectives": "tính từ", "nouns": "danh từ", "and": "và",
    },
}
# The model's own words stay English in every language, since "starts with b" hangs on them. For the Vietnamese pages,
# what the other sentence says, and the noun of "the cup full of sand".
GLOSS = {"She opened the": "cô ấy mở", "He painted the": "anh ấy sơn", "They sold the": "họ bán",
         "She found the": "cô ấy tìm thấy", "He dropped the": "anh ấy làm rơi",
         "box": "cái hộp", "bowl": "cái bát", "bag": "cái túi", "cup": "cái cốc", "can": "cái lon", "jar": "cái lọ"}
TEXT = "The robot"  # the overview: a text that grows word by word, with the three likeliest lines of each table
STEPS = [("", [("is", 24), ("picked", 11), ("was", 9)], "picked"),
         ("picked", [("up", 71), ("the", 12), ("a", 6)], "up"),
         ("picked up", [("the", 62), ("a", 21), ("his", 4)], "the")]


# ---- reading a table

def _sum(lines, test=lambda w: True) -> int:
    return sum(w["pct"] for w in lines if test(w))


def _kept(table) -> list:
    """The words that top-p sampling keeps: from the likeliest down, until they have 80% together."""
    out = []
    for w in table:
        out.append(w)
        if _sum(out) >= 80:
            break
    return out


# ---- drawing

def _aloud(table, lang) -> str:
    """A table in words, for whoever cannot see the drawing."""
    return ", ".join(f"{w['word']} ({WORDS[lang][w['kind']]}) {w['pct']}%" for w in table)


def _bar(f, x, y, width, height, color, opacity=0.45, dashed=False):
    """A bar from its left end (x, y), y its middle."""
    f.polygon([(x, y - height / 2), (x + width, y - height / 2), (x + width, y + height / 2), (x, y + height / 2)],
              color, opacity=opacity, stroke=dashed, width=1, dashed=dashed)


def _lines(f, x, y, table, bar, unit, step=24, kind=None, color=lambda w: "gray", lang="en"):
    """A table from its top line at y: words from x, kinds from `kind`, bars from `bar`, `unit` pixels to a percent."""
    for k, w in enumerate(table):
        at = y + k * step
        f.note((x, at), w["word"], "ink", anchor="start")
        if kind is not None:
            f.note((kind, at), WORDS[lang][w["kind"]], "gray", anchor="start")
        _bar(f, bar, at, w["pct"] * unit, step * 0.62, color(w))
        f.note((bar + w["pct"] * unit + 6, at), f"{w['pct']}%", "ink" if color(w) == "gray" else color(w), anchor="start")


def _heads(f, y, heads):
    for x, text in heads:
        f.note((x, y), text, "gray", anchor="start")


# ---- the overview

def one_at_a_time(p):
    """Three tables in a row: a word is drawn from each, joins the text, and the next table follows."""
    wide, gap = 196, 26
    f = canvas(3 * wide + 2 * gap, 132)
    for k, (text, lines, drawn) in enumerate(STEPS):
        x = k * (wide + gap)
        f.polygon([(x + 1, 6), (x + wide - 1, 6), (x + wide - 1, 32), (x + 1, 32)], "gray", opacity=0.08, width=1)
        f.note((x + 10, 19), f"{TEXT} {text} …".replace("  ", " "), "ink", anchor="start")
        table = [{"word": w, "pct": c} for w, c in lines]
        _lines(f, x + 10, 56, table, x + 62, 1.25, step=25, color=lambda w: "green" if w["word"] == drawn else "gray")
        if k:
            f.arrow((x - gap + 2, 19), (x - 4, 19), "gray", width=1.6)
    return f


# ---- checkpoints 1 and 2: the table

def your_table(p, lang="en"):
    """The table as given: seven lines."""
    unit, bar = 8, 152
    f = canvas(bar + p["table"][0]["pct"] * unit + 48, 32 + 24 * len(p["table"]), title=_aloud(p["table"], lang))
    _heads(f, 12, [(6, WORDS[lang]["word"]), (78, WORDS[lang]["kind"]), (bar, WORDS[lang]["chance"])])
    _lines(f, 6, 40, p["table"], bar, unit, kind=78, lang=lang)
    return f


def counted(p, lang="en"):
    """After checkpoint 1: a mark for each event a line belongs to; the lines with a mark are counted, once each."""
    unit, bar, dots = 8, 238, (104, 186)
    f = canvas(bar + p["table"][0]["pct"] * unit + 48, 32 + 24 * len(p["table"]))
    tests = [(lambda w: w["kind"] == p["kind"], "blue", WORDS[lang][p["kind"]]),
             (lambda w: w["word"][0] == p["letter"], "orange", WORDS[lang]["starts"].format(p["letter"]))]
    _heads(f, 12, [(6, WORDS[lang]["word"]), (bar, WORDS[lang]["chance"])])
    for x, (test, color, name) in zip(dots, tests):
        f.note((x, 12), name, color)
        for k, w in enumerate(p["table"]):
            if test(w):
                f.point((x, 40 + 24 * k), color=color, r=5)
    _lines(f, 6, 40, p["table"], bar, unit, color=lambda w: "green" if any(t(w) for t, *_ in tests) else "gray")
    return f


# ---- after checkpoint 2: the table as one strip

def rescaled(p, lang="en"):
    """The table as a strip of length 1, from the likeliest word; below it the kept words, stretched to the same length."""
    kept, width, left, high = _kept(p["table"]), 620, 4, 42
    total = _sum(kept)
    f = canvas(width + 2 * left, 176)
    top, low = 24, 108
    x = left
    for w in p["table"]:
        wide = width * w["pct"] / 100
        gone = w not in kept
        _strip(f, x, top, wide, high, w, f"{w['pct']}%", p["kind2"], gone)
        x += wide
    f.note((left, 11), WORDS[lang]["whole"], "gray", anchor="start")
    f.note((left + width, 11), WORDS[lang]["cut"], "gray", anchor="end")
    x = y = left
    for w in kept:
        a, b = width * w["pct"] / 100, width * w["pct"] / total
        f.segment((x + a, top + high + 2), (y + b, low - 2), "gray", width=1, dashed=True)
        _strip(f, y, low, b, high, w, f"{100 * w['pct'] / total:.1f}%", p["kind2"], False)
        x, y = x + a, y + b
    f.note((left, low + high + 14), WORDS[lang]["scaled"], "gray", anchor="start")
    return f


def _strip(f, x, y, wide, high, w, number, kind, gone):
    """One piece of a strip: a word and its chance, blue for the kind the question asks about, an empty frame if it is out."""
    color = "blue" if w["kind"] == kind else "gray"
    corners = [(x + 1, y), (x + wide - 1, y), (x + wide - 1, y + high), (x + 1, y + high)]
    f.polygon(corners, color, opacity=0 if gone else 0.18, width=1, dashed=gone)
    if not gone:
        f.note((x + wide / 2, y + high / 2 - 8), w["word"], "ink")
        f.note((x + wide / 2, y + high / 2 + 8), number, "blue" if color == "blue" else "gray")


# ---- checkpoint 3: two words

def two_tables(p, lang="en"):
    """The first word, and beside each of the two words the table that comes after it."""
    two, unit = p["two"], 2.0  # the longest bar is 70%
    every = [w for t in ("first", "after_x", "after_y") for w in two[t]]
    f = canvas(640, 256, title=_aloud(every, lang))
    _heads(f, 12, [(6, WORDS[lang]["first"]), (72, WORDS[lang]["kind"]), (142, WORDS[lang]["chance"])])
    for w, after, top in zip([next(w for w in two["first"] if w["word"] == t) for t in (two["x"], two["y"])],
                             (two["after_x"], two["after_y"]), (36, 174)):
        mid = top + 1.5 * 22
        _lines(f, 6, mid, [w], 142, 1.2, kind=72, lang=lang)
        f.arrow((272, mid), (318, mid), "gray", width=1.6)
        f.note((330, top - 24), WORDS[lang]["second"].format(w["word"]), "gray", anchor="start")
        _lines(f, 330, top, after, 460, unit, step=22, kind=390, lang=lang)
    return f


def tree(p, lang="en"):
    """After checkpoint 3: the four paths of two words, each with its product; green the paths with an adjective."""
    s, two = show(p, lang)["path"], p["two"]
    f = canvas(620, 232)
    root, xs, ends = (14, 116), (190, 372), (32, 84, 148, 200)
    for word, share, y, pair in ((two["x"], s["a"], 58, (ends[0], ends[1])), (two["y"], s["not_a"], 174, (ends[2], ends[3]))):
        blue = word == two["x"]
        half = 3.2 * len(word) + 6  # the branches stop and start just beside the word
        color = "blue" if blue else "gray"
        f.segment(root, (xs[0] - half, y), color, width=2)
        f.note(((root[0] + xs[0] - half) / 2, (root[1] + y) / 2 + (-14 if blue else 14)), share, color)
        f.note((xs[0], y), word, "ink")
        rows = s["rows"][:2] if blue else s["rows"][2:]
        for y2, r in zip(pair, rows):
            c = "blue" if r["adjective"] else "gray"
            f.segment((xs[0] + half, y), (xs[1] - 44, y2), c, width=2)
            f.note(((xs[0] + half + xs[1] - 44) / 2, (y + y2) / 2 + (-12 if y2 < y else 12)), r["share"], c)
            f.note((xs[1] - 36, y2), WORDS[lang]["adjective" if r["adjective"] else "not"], "ink", anchor="start")
            f.note((xs[1] + 54, y2), f"{r['first']} · {r['share']} = {r['product']}", "green" if r["counts"] else "gray", anchor="start")
    f.point(root, color="gray", r=3)
    return f


# ---- numbers for the pages

def _dec(v, least=2) -> str:
    """An exact decimal, with at least `least` digits after the point."""
    s = f"{float(v):.6f}".rstrip("0")
    whole, _, digits = s.partition(".")
    return f"{whole}.{digits.ljust(least, '0')}"


def _names(words, lang) -> str:
    """Words of the model in a sentence: `red`, `blue` and `old`."""
    ticks = [f"`{w}`" for w in words]
    return ticks[0] if len(ticks) == 1 else f"{', '.join(ticks[:-1])} {WORDS[lang]['and']} {ticks[-1]}"


def _frac(v: Fraction) -> str:
    return rf"\frac{{{v.numerator}}}{{{v.denominator}}}"


def show(p, lang="en"):
    pct = lambda n: _dec(Fraction(n, 100))
    table, lost, two = p["table"], p["lost"], p["two"]
    is_a, is_b = lambda w: w["kind"] == p["kind"], lambda w: w["word"][0] == p["letter"]
    marked, rest = [w for w in table if is_a(w) or is_b(w)], [w for w in table if not (is_a(w) or is_b(w))]
    overlap = [w for w in table if is_a(w) and is_b(w)]
    one = {
        "sum": " + ".join(pct(w["pct"]) for w in marked), "either": pct(_sum(marked)), "neither": pct(_sum(rest)),
        "rest": _names([w["word"] for w in rest], lang), "A": pct(_sum(table, is_a)), "B": pct(_sum(table, is_b)),
        "twice": pct(_sum(table, is_a) + _sum(table, is_b)), "overlap": _names([w["word"] for w in overlap], lang), "overlaps": len(overlap),
        "overlap_sum": pct(_sum(overlap)),
        "lost_A": pct(lost["A"]), "lost_B": pct(lost["B"]), "lost_either": pct(lost["either"]),
        "lost_both": pct(lost["A"] + lost["B"] - lost["either"]),
        "lost_gloss": GLOSS[lost["text"]],
    }
    chance = {w["word"]: w["pct"] for w in table}
    left = 100 - chance[p["banned"]]
    ban = Fraction(chance[p["asked"]], left)
    kept = _kept(table)
    of_kind = [w for w in kept if w["kind"] == p["kind2"]]
    total, part = _sum(kept), _sum(of_kind)
    top = Fraction(part, total)
    cut = {
        "banned": pct(100 - left), "left": pct(left), "asked": pct(chance[p["asked"]]), "ban": _frac(ban), "ban_dec": f"{float(ban):.4f}",
        "count": len(kept), "total": pct(total), "of_kind": _names([w["word"] for w in of_kind], lang), "of_kinds": len(of_kind),
        "part": pct(part), "part_sum": " + ".join(pct(w["pct"]) for w in of_kind), "top": _frac(top), "top_dec": f"{float(top):.4f}",
        "lost": 100 - total,
    }
    a, n, m = (_sum(t, lambda w: w["kind"] == "adjective") for t in (two["first"], two["after_x"], two["after_y"]))
    rows = [{"first": pct(f), "share": pct(s), "product": _dec(Fraction(f * s, 10000)), "adjective": adj, "counts": counts}
            for f, s, adj, counts in ((a, n, True, True), (a, 100 - n, False, True), (100 - a, m, True, True), (100 - a, 100 - m, False, False))]
    second = {
        "a": pct(a), "not_a": pct(100 - a), "n": pct(n), "not_m": pct(100 - m), "rows": rows,
        "n_sum": " + ".join(pct(w["pct"]) for w in two["after_x"] if w["kind"] == "adjective"),
        "pair": rows[0]["product"], "none": rows[3]["product"], "some": _dec(1 - Fraction((100 - a) * (100 - m), 10000)),
        "same": _dec(Fraction(a * a, 10000)), "y_gloss": GLOSS[two["y"]],
    }
    words = {k + end: v for end, kind in (("", p["kind"]), ("2", p["kind2"]))
             for k, v in (("a_kind", WORDS[lang]["a " + kind]), ("kinds", WORDS[lang][kind + "s"]))}
    return {"one": one, "cut": cut, "path": second, **words}
