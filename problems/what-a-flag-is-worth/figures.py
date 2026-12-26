"""Figures of what-a-flag-is-worth (D-020).

One colour for one role on every page: orange is the cause that is asked about (a generated picture; a fox), blue is
everything else that can get the sign (a real photo; a cat or a dog), gray is what has no sign, green a result, purple
a wrong label. Briefs draw the rates as they are given: no product and no share of the flagged ones. What is counted
stands on the after pages, as areas.

`show(p, lang)` gives the pages the products, fractions and decimals that they write out.
"""
from fractions import Fraction

from draw import Graph, canvas, cases, row, strip, tree

WORDS = {
    "en": {
        "cause": "cause", "sign": "sign", "generated": "generated", "real": "real photo", "reals": "real photos",
        "flag": "flag", "no flag": "no flag", "is generated": "the picture is generated", "has flag": "it has a flag",
        "is fox": "the photo shows a fox", "says fox": "its label is “fox”", "in 100": "{} of 100", "how many": "how many?",
        "with flag": "{} with a flag", "first": "first site: {}% generated", "second": "second site: {}% generated", "is worth": "a flag is worth {}",
        "mistakes": "real photos with a flag, of every 1,000", "worth": "what a flag is worth", "old": "old filter", "new": "new filter",
        "cat": "cat", "dog": "dog", "fox": "fox", "row": "{}: {}% of the photos", "label": "label “{}”",
        "labelled": "labelled “fox”: {}% of the photos", "mislabelled": "a wrong label: {}% of the photos",
        "about": "about", "short": "generated",
    },
    "vi": {
        "cause": "nguyên nhân", "sign": "dấu hiệu", "generated": "ảnh do AI tạo", "real": "ảnh thật", "reals": "ảnh thật",
        "flag": "có cờ", "no flag": "không có cờ", "is generated": "bức ảnh do AI tạo", "has flag": "nó có cờ",
        "is fox": "ảnh chụp một con cáo", "says fox": "nhãn của nó là “cáo”", "in 100": "{} trong 100", "how many": "bao nhiêu?",
        "with flag": "{} ảnh có cờ", "first": "trang thứ nhất: {}% do AI tạo", "second": "trang thứ hai: {}% do AI tạo", "is worth": "một cờ đáng tin đến {}",
        "mistakes": "số ảnh thật có cờ, trong mỗi 1\u00a0000 ảnh thật", "worth": "một cờ đáng tin đến đâu", "old": "bộ lọc cũ", "new": "bộ lọc mới",
        "cat": "mèo", "dog": "chó", "fox": "cáo", "row": "{}: {}% số ảnh", "label": "nhãn “{}”",
        "labelled": "nhãn “cáo”: {}% số ảnh", "mislabelled": "nhãn sai: {}% số ảnh",
        "about": "khoảng", "short": "do AI tạo",
    },
}
ANIMALS = ("cat", "dog", "fox")


# ---- the overview

def two_directions(p, lang="en"):
    """Two pairs of a cause and its sign: how often the sign shows is known, how often the cause is there is asked."""
    W = WORDS[lang]
    f = canvas(620, 196)
    wide, high, right = 190, 46, 430
    f.note((wide / 2, 10), W["cause"], "gray")
    f.note((right + wide / 2, 10), W["sign"], "gray")
    for y, cause, sign, known in ((24, "is generated", "has flag", 87), (126, "is fox", "says fox", 77)):
        for x, text, color in ((0, cause, "orange"), (right, sign, "gray")):
            f.polygon([(x + 1, y), (x + wide - 1, y), (x + wide - 1, y + high), (x + 1, y + high)], color, opacity=0.12, width=1.2)
            f.note((x + wide / 2, y + high / 2), W[text], "ink")
        f.arrow((wide + 8, y + 14), (right - 8, y + 14), "gray", width=1.8)
        f.note(((wide + right) / 2, y + 3), W["in 100"].format(known), "gray")
        f.arrow((right - 8, y + 34), (wide + 8, y + 34), "green", width=1.8)
        f.note(((wide + right) / 2, y + 46), W["how many"], "green")
    return f


# ---- checkpoints 1 to 3: the rates as a tree, as they are given

def _tree(share, hit, false, lang):
    """One upload in two steps. `false` is None while it is not known."""
    W = WORDS[lang]
    pct = lambda v: "?" if v is None else f"{v}%"
    rest = lambda v: None if v is None else 100 - v
    return tree([
        (pct(share), W["generated"], "orange", [(pct(hit), W["flag"], "orange", "", None), (pct(100 - hit), W["no flag"], "gray", "", None)]),
        (pct(100 - share), W["real"], "blue", [(pct(false), W["flag"], "blue", "", None), (pct(rest(false)), W["no flag"], "gray", "", None)]),
    ])


def first_site(p, lang="en"):
    return _tree(p["rare"], p["hit"], p["mistaken"], lang)


def second_site(p, lang="en"):
    return _tree(p["common"], p["hit"], p["mistaken"], lang)


def new_filter(p, lang="en"):
    return _tree(p["rare"], p["hit"], None, lang)


# ---- after 1 and 2: all uploads as an area, the flagged part coloured

def _site(share, hit, false, size):
    s, h, a = (v / 100 for v in (share, hit, false))
    return cases([(s, "", [(h, "", "orange"), (1 - h, "", None)]), (1 - s, "", [(a, "", "blue"), (1 - a, "", None)])], size)


def all_uploads(p, lang="en"):
    """After checkpoint 1: 10,000 uploads; the generated ones are a thin column, the flagged real ones a low band."""
    W = WORDS[lang]
    s, (wide, high) = show(p, lang)["one"], (600, 180)
    f = _site(p["rare"], p["hit"], p["mistaken"], (wide, high))
    x, base = wide * p["rare"] / 100, 24 + high
    f.note((1, 11), f"{s['generated']} {W['generated']}", "orange", anchor="start")
    f.note((wide, 11), f"{s['real']} {W['reals']}", "blue", anchor="end")
    f.note((x + 8, base - high * p["hit"] / 200), W["with flag"].format(s["right"]), "orange", anchor="start")
    f.note((x + (wide - x) / 2, base - high * p["mistaken"] / 100 - 11), W["with flag"].format(s["wrong"]), "blue")
    return f


def only_flagged(p, lang="en"):
    """After checkpoint 1: the flagged uploads alone, as one strip."""
    W = WORDS[lang]
    s = show(p, lang)["one"]
    worth = Fraction(p["rare"] * p["hit"], p["rare"] * p["hit"] + (100 - p["rare"]) * p["mistaken"])
    return strip([(worth, W["short"], s["right"], "orange"), (1 - worth, W["reals"], s["wrong"], "blue")])


def two_sites(p, lang="en"):
    """After checkpoint 2: the same heights, other widths."""
    W = WORDS[lang]
    n = show(p, lang)
    sites = [_site(p[k], p["hit"], p["mistaken"], (300, 170)) for k in ("rare", "common")]
    for f, name, k in zip(sites, ("first", "second"), ("rare", "common")):
        f.note((151, 11), W[name].format(p[k]), "ink")
    return row(*sites, captions=[W["is worth"].format(n[k]["worth_about"]) for k in ("one", "two")], gap=30)


# ---- after 3: what a flag is worth, for every number of mistakes

def worth_by_mistakes(p, lang="en"):
    W = WORDS[lang]
    r, h, want = p["rare"] / 100, p["hit"] / 100, p["want"] / 100
    old = 10 * p["mistaken"]
    worth = lambda n: r * h / (r * h + (1 - r) * n / 1000)
    need = 1000 * r * h * (1 - want) / want / (1 - r)
    end = old + 10
    f = Graph((0, end), (0, 1), size=(480, 210), names=(W["mistakes"], W["worth"]),
              xticks=[t for t in range(0, end + 1, 10 if end > 40 else 5)], yticks=(0, 0.25, 0.5, 0.75, 1))
    f.curve(worth, 0, end, color="ink")
    for n, color, name in ((need, "green", "new"), (old, "gray", "old")):
        f.segment((n, 0), (n, worth(n)), color, width=1.2, dashed=True)
        f.point((n, worth(n)), color=color, r=4.5)
        f.note((n, worth(n)), W[name], color, offset=(10, -10) if name == "new" else (0, -14), anchor="start" if name == "new" else "middle")
    return f


# ---- checkpoint 4: three animals

def label_table(p, lang="en"):
    """The table as given: a row for each animal, a column for each label."""
    W = WORDS[lang]
    s, t = p["photos"]["shares"], p["photos"]["table"]
    left, top, cell = 170, 30, (92, 34)
    f = canvas(left + 3 * cell[0] + 6, top + 3 * cell[1] + 6)
    f.matrix([[f"{v}%" for v in r] for r in t], at=(left, top), cell=cell, brackets=False)
    for k, a in enumerate(ANIMALS):
        f.note((left - 12, top + (k + 0.5) * cell[1]), W["row"].format(W[a], s[k]), "orange" if a == "fox" else "blue", anchor="end")
        f.note((left + (k + 0.5) * cell[0], 14), W["label"].format(W[a]), "ink")
    return f


def fox_labels(p, lang="en"):
    """After checkpoint 4: the square of all photos, once with the fox labels coloured, once with the wrong labels."""
    W = WORDS[lang]
    s, t, n = p["photos"]["shares"], p["photos"]["table"], show(p, lang)["four"]
    size = (290, 200)
    says = [(s[k] / 100, W[a], [(t[k][2] / 100, "", "orange" if a == "fox" else "blue"), (1 - t[k][2] / 100, "", None)]) for k, a in enumerate(ANIMALS)]
    wrong = [(s[k] / 100, W[a], [(1 - t[k][k] / 100, "", "purple"), (t[k][k] / 100, "", None)]) for k, a in enumerate(ANIMALS)]
    return row(cases(says, size), cases(wrong, size), gap=30,
               captions=[W["labelled"].format(n["labelled_pct"]), W["mislabelled"].format(n["mislabelled_pct"])])


# ---- numbers for the pages

def _dec(v, least=2) -> str:
    """An exact decimal, with at least `least` digits after the point."""
    s = f"{float(v):.6f}".rstrip("0")
    whole, _, digits = s.partition(".")
    return f"{whole}.{digits.ljust(least, '0')}"


def _round(v, digits=4) -> str:
    """Rounded as at school, a half upwards: 13/32 is 0.4063."""
    n = int(Fraction(v) * 10**digits + Fraction(1, 2))
    return f"{Fraction(n, 10**digits):.{digits}f}"


def _is(v, digits=4) -> str:
    """What follows a fraction in a formula: its decimal, after "=" when that is exact and "\\approx" when it is rounded;
    nothing for a whole number, which the fraction has given already."""
    v = Fraction(v)
    if v.denominator == 1:
        return ""
    return f"= {_dec(v, 0)}" if (v * 10**digits).denominator == 1 else rf"\approx {_round(v, digits)}"


def _about(v, lang) -> str:
    """The same decimal inside a sentence: 0.175, or "about 0.1327"."""
    return _is(v).replace("= ", "").replace(r"\approx", WORDS[lang]["about"])


def _number(v, lang) -> str:
    """A number of pictures: 9,900, and in Vietnamese 9 900, with a space that does not break."""
    assert Fraction(v).denominator == 1, v
    return f"{int(v):,}".replace(",", "," if lang == "en" else "\u00a0")


def _in_maths(numbers: dict) -> dict:
    """The counts once more under "m" for formulas, where a bare comma would get a space after it, 9{,}900,
    and the Vietnamese space would vanish, 9\\,900."""
    return {**numbers, "m": {k: v.replace(",", "{,}").replace("\u00a0", r"\,") for k, v in numbers.items() if isinstance(v, str)}}


def _frac(v: Fraction) -> str:
    return str(v.numerator) if v.denominator == 1 else rf"\frac{{{v.numerator}}}{{{v.denominator}}}"


def show(p, lang="en"):
    _count = lambda v: _number(v, lang)
    F = Fraction
    r, h, a, s, w = (F(p[k], 100) for k in ("rare", "hit", "mistaken", "common", "want"))
    right, wrong = 10000 * r * h, 10000 * (1 - r) * a
    worth = right / (right + wrong)
    one = {
        "generated": _count(10000 * r), "real": _count(10000 * (1 - r)), "hit": _dec(h), "false": _dec(a), "right": _count(right),
        "wrong": _count(wrong), "flags": _count(right + wrong), "times": _count((1 - r) / r), "worth": _frac(worth),
        "worth_is": _is(worth), "worth_about": _about(worth, lang),
    }
    worth2, missed, passed = s * h / (s * h + (1 - s) * a), s * (1 - h), (1 - s) * (1 - a)
    two = {
        "s": _dec(s), "not_s": _dec(1 - s), "hit": _dec(h), "false": _dec(a), "miss": _dec(1 - h), "pass": _dec(1 - a),
        "right": _dec(s * h), "flagged": _dec(s * h + (1 - s) * a), "worth": _frac(worth2), "worth_is": _is(worth2), "worth_about": _about(worth2, lang),
        "missed": _dec(missed), "unflagged": _dec(missed + passed), "quiet": _frac(missed / (missed + passed)),
        "quiet_is": _is(1000 * missed / (missed + passed)), "notes": _round(1000 * missed / (missed + passed), 0), "half_is": _is(h / (h + a), 2),
    }
    may = right * (1 - w) / w
    need = 1000 * may / (10000 * (1 - r))
    three = {
        "right": _count(right), "want": _dec(w), "flags": _count(right + may), "wrong": _count(may),
        "need": _frac(need), "need_is": _is(need), "may": 100 - p["want"], "slip": 10 * (100 - p["want"]),
        "all_found_is": _is(10000 * r / (10000 * r + wrong), 2),
    }
    shares, table = [F(v, 100) for v in p["photos"]["shares"]], [[F(v, 100) for v in line] for line in p["photos"]["table"]]
    fox = [c * line[2] for c, line in zip(shares, table)]
    errors = [1 - line[k] for k, line in enumerate(table)]
    trust, mis = fox[2] / sum(fox), sum(c * e for c, e in zip(shares, errors))
    four = {
        "fox_sum": " + ".join(rf"{_dec(c)} \cdot {_dec(line[2])}" for c, line in zip(shares, table)),
        "fox_products": " + ".join(_dec(v) for v in fox), "labelled": _dec(sum(fox)), "right": _dec(fox[2]),
        "trust": _frac(trust), "trust_is": _is(trust), "doubt_pct": _round(100 * (1 - trust), 0),
        "wrong_sum": " + ".join(rf"{_dec(c)} \cdot {_dec(e)}" for c, e in zip(shares, errors)), "mislabelled": _dec(mis),
        "mislabelled_pct": _dec(100 * mis, 0).rstrip("."), "labelled_pct": _dec(100 * sum(fox), 0).rstrip("."),
        "cat_wrong": rf"{p['photos']['table'][0][1]}\% + {p['photos']['table'][0][2]}\% = {int(100 * errors[0])}\%",
        "errors": " + ".join(rf"{int(100 * e)}\%" for e in errors), "mean_is": (_is(100 * sum(errors) / 3, 1) or f"= {_dec(100 * sum(errors) / 3, 0)}").rstrip(".") + r"\%",
    }
    return {"one": _in_maths(one), "two": two, "three": _in_maths(three), "four": four}
