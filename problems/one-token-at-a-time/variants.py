"""Variants of one-token-at-a-time (F-011).

What varies: the seven words of the table and their chances; which event checkpoint 1 asks about ("adjective or
starts with b" on even indices, "noun or starts with b" on odd ones, with the letter b, c or s); which word is
forbidden in checkpoint 2 (the likeliest, the second or the third, by index); whether its second question counts
adjectives or nouns; and the tables of the second word in checkpoint 3.

All chances are whole percents, so every answer is a short fraction. The two words that checkpoint 3 keeps are two
lines of the same table, an adjective and a noun, with chances such as 12 and 28: scaled up to 1 they are 30% and 70%.

Each part is drawn again until no wrong method and no lazy guess comes near a reference value; the rules are written
out below, each naming the wrong answer it is there for. This file reads no other file of the problem, so the variants
stay the same when a reference or a wrong answer is edited or added.
"""
from fractions import Fraction as F

COUNT = 30
MARGIN = F(1, 200)  # a wrong value must miss by this much, 50 times the form's tolerance
APART = F(1, 1000)  # and a number that stands on a page by this much
CUT = 80            # top-p sampling: the kept words have at least this many percent together

# Numbers that stand on the pages as examples: no answer may be one of them.
EXAMPLES = [F(k, 100) for k in (24, 11, 9, 71, 12, 6, 62, 21, 4,       # the overview's figure
                                50, 25, 15, 10, 75, 90, 80, 35)]       # the top-p example, "35% is 0.35"

ADJECTIVES = {"b": ["blue", "big", "broken"], "c": ["clean", "cheap"], "s": ["small", "soft"],
              "": ["red", "old", "new", "green", "heavy", "tiny"]}
NOUNS = {"b": ["ball", "book", "box", "bowl", "bag"], "c": ["cup", "coin", "card", "can"],
         "s": ["spoon", "stone", "sock", "shoe"], "": ["key", "pen", "lamp", "plate", "jar", "hat"]}
HOLDS = ["box", "bowl", "bag", "cup", "can", "jar"]  # "the cup full of ...": an adjective may follow these nouns
FOLLOW = {  # the adjectives that may follow an adjective, in natural English
    "blue": ["wooden", "plastic"], "red": ["wooden", "plastic"], "green": ["wooden", "plastic"],
    "big": ["red", "old", "wooden"], "small": ["red", "old", "wooden"], "tiny": ["red", "old", "wooden"],
    "old": ["red", "blue", "wooden"], "new": ["red", "blue", "plastic"], "broken": ["red", "old", "wooden"],
    "clean": ["white", "blue", "plastic"], "cheap": ["red", "blue", "plastic"], "heavy": ["old", "red", "wooden"],
    "soft": ["red", "blue", "white"],
}
THINGS = ["chair", "toy", "box", "ball", "cup", "bag", "bowl"]  # the nouns that may follow an adjective
LINKS = ["and", "from", "with"]                                # what else may follow a noun
OTHERS = ["She opened the", "He painted the", "They sold the", "She found the", "He dropped the"]  # another sentence


def _pick(rng, items, n=None):
    """n different items in a random order (one item without n)."""
    k = rng.permutation(len(items))
    return items[int(k[0])] if n is None else [items[int(i)] for i in k[:n]]


def _clear(value: F, wrong, givens) -> bool:
    """The value is not 0, 1 or a half, none of the wrong values, no number copied from the page (`givens`, lines of
    a table) and none of its examples."""
    copied = EXAMPLES + [F(w["pct"], 100) for w in givens]
    return (0 < value < 1 and abs(value - F(1, 2)) >= MARGIN and all(abs(value - w) >= MARGIN for w in wrong)
            and all(abs(value - g) >= APART for g in copied))


def _sum(lines, test=lambda w: True) -> int:
    return sum(w["pct"] for w in lines if test(w))


def _words(rng, kind: str) -> tuple[str, list[dict], str, str]:
    """The letter, the seven words (three adjectives, four nouns), and the pair kept in checkpoint 3."""
    while True:
        letter = _pick(rng, ["b", "c", "s"])
        # the event "kind or letter" leaves at least two lines out, so `neither` is never one line of the table
        two = kind == "adjective" and rng.random() < 0.4  # two adjectives and one noun with the letter, or one and two
        a = _pick(rng, ADJECTIVES[letter], 2 if two else 1)
        n = _pick(rng, NOUNS[letter], 1 if two else 2)
        a += _pick(rng, ADJECTIVES[""], 3 - len(a))
        n += _pick(rng, NOUNS[""], 4 - len(n))
        full = [w for w in n if w in HOLDS]
        if full:
            words = [{"word": w, "kind": "adjective"} for w in a] + [{"word": w, "kind": "noun"} for w in n]
            return letter, words, _pick(rng, a), _pick(rng, full)


def _chances(rng, words, x: str, y: str) -> list[dict] | None:
    """Whole percents for the seven words, all different, 100 together; those of x and y are in a whole ratio."""
    a, b = int(rng.integers(5, 25)), int(rng.integers(8, 33))
    share = F(100 * a, a + b)  # percent of x when only x and y are kept
    if a == b or share.denominator != 1 or share % 5 or not 20 <= share <= 60:
        return None
    left = 100 - a - b
    rest = [int(v) for v in rng.integers(4, 27, size=4)]
    rest.append(left - sum(rest))
    if not 4 <= rest[-1] <= 26 or len({a, b, *rest}) < 7:
        return None
    rest = iter(rest)
    table = [{**w, "pct": a if w["word"] == x else b if w["word"] == y else next(rest)} for w in words]
    return sorted(table, key=lambda w: -w["pct"])


def _one_word(table, kind: str, letter: str) -> bool:
    """Checkpoint 1, the first two fields."""
    is_a, is_b = lambda w: w["kind"] == kind, lambda w: w["word"][0] == letter
    A, B = F(_sum(table, is_a), 100), F(_sum(table, is_b), 100)
    both = F(_sum(table, lambda w: is_a(w) and is_b(w)), 100)
    either = A + B - both
    count = F(sum(is_a(w) or is_b(w) for w in table), 7)
    # wa_overlap_counted_twice: A + B; wa_not_both: A + B - 2 both; wa_lines_counted: the share of the lines;
    # wa_multiplied: A B as the overlap; and one of the two alone. As 1 - s for `neither`, `both` is wa_neither_as_not_both
    slips = [A + B, A + B - 2 * both, count, A * B, A + B - A * B, A, B, both]
    return _clear(either, slips + [1 - either], table) and _clear(1 - either, [1 - s for s in slips], table)


def _lost_table(rng, table, kind, letter) -> dict | None:
    """Checkpoint 1, the third field: three sums of another table."""
    A, B, both = int(rng.integers(30, 66)), int(rng.integers(20, 56)), int(rng.integers(6, 25))
    either = A + B - both
    if len({A, B, either}) < 3 or both > min(A, B) - 6 or not 40 <= either <= 90:
        return None
    a, b, e, v = (F(k, 100) for k in (A, B, either, both))
    # wa_overlap_counted_twice: both = A + B; wa_multiplied: A B; wa_not_both: what only one of them has, halved or not;
    # wa_rest_of_the_table: 1 - either, or what is left after one of the sums
    slips = [a + b, a * b, a, b, e, 1 - e, e - a, e - b, 1 - a, 1 - b, abs(a - b), a + b - 1, 2 * e - a - b]
    if not _clear(v, slips, table):
        return None
    # the two tables stand on one page: no number of this one is an answer about the other
    here = _sum(table, lambda w: w["kind"] == kind or w["word"][0] == letter)
    if {A, B, either, both} & {here, 100 - here}:
        return None
    return {"text": _pick(rng, OTHERS), "A": A, "B": B, "either": either}


def _kept(table) -> list[dict]:
    """What top-p sampling keeps: the likeliest words until they have at least CUT percent together."""
    out = []
    for w in table:
        out.append(w)
        if _sum(out) >= CUT:
            return out
    return out


def _smaller(rng, table, rank: int, kind: str) -> dict | None:
    """Checkpoint 2: the forbidden word, the word asked for, and the kind that top-p sampling is asked about."""
    is_k = lambda w: w["kind"] == kind
    banned = table[rank]
    asked = _pick(rng, [w for w in table if w is not banned])
    b, a = F(banned["pct"], 100), F(asked["pct"], 100)
    # wa_not_rescaled: a; wa_shared_out_evenly: a + b/6; wa_condition_the_wrong_way: a/b;
    # wa_grown_by_what_went: a (1 + b)
    if a < F(6, 100) or not _clear(a / (1 - b), [a, b, a + b / 6, a / b, a * (1 + b), 1 - b, F(1, 6), F(1, 7)], table):
        return None

    keep = _kept(table)
    s, k = _sum(keep), _sum(keep, is_k)
    before = keep[:-1]
    # never 80% exactly, nor close to it: what is kept must not depend on how "at least" is read; and one line of the
    # kind goes while another stays, or the cut would not matter. Two lines go at least: a cut that shows
    if s < 83 or _sum(before) > 78 or len(table) - len(keep) < 2 or keep[-1]["pct"] < 7 or not (0 < k < _sum(table, is_k)):
        return None
    top = F(k, s)
    without = [{**w, "pct": F(100 * w["pct"], 100 - banned["pct"])} for w in table if w is not banned]
    still = _kept(without)
    slips = [
        F(k, 100),                                # wa_not_rescaled
        F(k, CUT),                                # wa_divided_by_the_80
        F(k, _sum(table, is_k)),                  # wa_condition_the_wrong_way
        F(_sum(table, is_k), s),                  # wa_cut_words_still_counted
        F(_sum(table, is_k), 100),                # the old table
        F(_sum(before, is_k), _sum(before)),      # wa_stops_below_80
        F(sum(map(is_k, keep)), len(keep)),       # wa_lines_counted
        F(_sum(still, is_k)) / _sum(still),       # wa_ban_still_on
        F(k, 100) + F(100 - s, 100) * F(sum(map(is_k, keep)), len(keep)),  # wa_shared_out_evenly
        1 - top,                                  # the other kind
        F(s, 100), F(keep[0]["pct"], s),
    ]
    if not _clear(top, slips, table):
        return None
    # wa_grown_by_what_went: with little gone, k (1 + gone) comes near k / (1 - gone), so it needs only the smaller margin
    if abs(top - F(k, 100) * (1 + F(100 - s, 100))) < APART:
        return None
    return {"banned": banned["word"], "asked": asked["word"], "kind2": kind}


def _percents(rng, n: int, total: int) -> list[int] | None:
    """n different multiples of 5, `total` together."""
    out = [5 * int(v) for v in rng.integers(1, 13, size=n - 1)]
    out.append(total - sum(out))
    return out if out[-1] >= 5 and len(set(out)) == n else None


def _lines(words, kinds, chances) -> list[dict]:
    lines = [{"word": w, "kind": k, "pct": c} for w, k, c in zip(words, kinds, chances)]
    return sorted(lines, key=lambda w: -w["pct"])


def _two_words(rng, table, x: str, y: str) -> dict | None:
    """Checkpoint 3: only x (an adjective) and y (a noun) are kept for the first word, and each has a table after it."""
    px, py = (next(w["pct"] for w in table if w["word"] == t) for t in (x, y))
    first = 100 * px // (px + py)
    n = 5 * int(rng.integers(3, 10))           # percent: an adjective after the adjective, two lines of its table
    m = 5 * int(rng.integers(1, 6))            # an adjective after the noun, one line
    adj, things, links = _percents(rng, 2, n), _percents(rng, 2, 100 - n), _percents(rng, 3, 100 - m)
    if not (adj and things and links) or len(set(adj + things)) < 4 or m in links:
        return None
    a, n1, m1 = F(first, 100), F(n, 100), F(m, 100)
    pair, some = a * n1, 1 - (1 - a) * (1 - m1)
    big = F(max(adj), 100)
    pair_slips = [
        a * a,                    # wa_same_table_twice
        n1,                       # wa_first_word_forgotten
        a + n1, (a + n1) / 2,     # wa_added
        a * big, a * F(min(adj), 100),  # wa_one_line_of_two
        a * m1, n1 * m1,          # the table after the wrong word: wa_tables_swapped
        a, m1, a * (1 - n1), (1 - a) * m1,
    ]
    some_slips = [
        1 - (1 - a) ** 2,         # wa_same_table_twice
        1 - (1 - a) * (1 - n1),   # wa_tables_swapped
        a, m1, n1, a + m1, a + n1, a + n1 + m1,  # wa_first_word_forgotten, wa_added
        a + pair + (1 - a) * m1,  # wa_overlap_counted_twice
        a * (1 - n1) + (1 - a) * m1,  # wa_exactly_one
        1 - pair, 1 - some, 1 - a, 1 - m1, pair,
    ]
    start = _lines([x, y], ["adjective", "noun"], [first, 100 - first])
    after_x = _lines(_pick(rng, FOLLOW[x], 2) + _pick(rng, THINGS, 2), ["adjective"] * 2 + ["noun"] * 2, adj + things)
    after_y = _lines(["full"] + LINKS, ["adjective"] + ["other"] * 3, [m] + links)
    givens = start + after_x + after_y
    if not _clear(pair, pair_slips, givens) or not _clear(some, some_slips, givens):
        return None
    return {"x": x, "y": y, "first": start, "after_x": after_x, "after_y": after_y}


def make(rng, index) -> dict:
    kind = "noun" if index % 2 else "adjective"          # checkpoint 1 asks about this kind, or the letter
    rank = (index // 2) % 3                              # checkpoint 2 forbids this line of the table, from the top
    kind2 = "noun" if (index // 6) % 2 else "adjective"  # and asks what top-p sampling does to this kind
    while True:
        letter, words, x, y = _words(rng, kind)
        for _ in range(4000):
            table = _chances(rng, words, x, y)
            if table is None or not _one_word(table, kind, letter):
                continue
            smaller = _smaller(rng, table, rank, kind2)
            if smaller is None:
                continue
            lost = next((d for d in (_lost_table(rng, table, kind, letter) for _ in range(200)) if d), None)
            two = next((d for d in (_two_words(rng, table, x, y) for _ in range(400)) if d), None)
            if lost and two:
                return {"kind": kind, "letter": letter, "table": table, "lost": lost, **smaller, "two": two}
