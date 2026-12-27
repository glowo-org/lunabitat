"""Variants of better-twice-worse-together (F-011).

What varies: how often each of the two programs gets a printed and a handwritten page right (`A` and `B`, in percent,
printed first), how much of the test of each was handwritten (`a_hand`, `b_hand`, in percent), and how many printed and
handwritten pages the office scans in a day (`office`). Checkpoint 1 asks for a table of the learner's own, so its
question is the same on every variant; its page after builds a table from `A` and `B`.

On even indices A loses more than B when a page is handwritten, on odd ones B does. On every third index most pages of
the office are handwritten, on the others most are printed.

Every share is a multiple of 5%, so the counts are whole and every answer is a short decimal or a fraction with a
denominator of at most 20.

Programs are kept, and a day of the office is drawn again, until no wrong method and no lazy guess comes near an answer;
the rules are written out below, each naming the wrong answer it is there for. This file reads no other file of the problem, so the variants stay the
same when a reference or a wrong answer is edited or added.
"""
from fractions import Fraction as F
from functools import cache
from itertools import product

import numpy as np

COUNT = 30
FAR = F(1, 100)                                             # a wrong share misses by a point, 100 times the form's tolerance
EXAMPLES = [F(7, 16), F(35, 100), F(71, 100), F(78, 100)]   # numbers of the overview and its figure: nobody's answer
DEMO = F(1, 10)                                             # the page after checkpoint 1: this much of a test is of one kind


def _far(value, others) -> bool:
    return all(abs(value - o) > FAR for o in others)


def _over(printed, hand, mix):
    """The overall share of a program on a test with this share of handwritten pages."""
    return (1 - mix) * printed + mix * hand


def _rounds_away(d: dict) -> bool:
    """Checkpoint 2: the mix rounded to two decimals is not let pass (wa_two_decimals)."""
    A, B, h = ([F(v, 100) for v in d["A"]], [F(v, 100) for v in d["B"]], F(d["b_hand"], 100))
    mix = (A[0] - _over(*B, h)) / (A[0] - A[1])
    return abs(mix - F(round(100 * mix), 100)) > F(1, 1000)


def _programs(a1: int, a2: int, b1: int, b2: int, b_hand: int) -> dict | None:
    """Checkpoint 2: the four shares, and the test of B."""
    givens = [a1, a2, b1, b2, b_hand]
    if len(set(givens)) < 5 or not (5 <= a1 - b1 <= 15 and 5 <= a2 - b2 <= 15):
        return None
    if a1 - a2 == b1 - b2 or min(a1 - a2, b1 - b2) < 15:
        return None
    A, B, h = (F(a1, 100), F(a2, 100)), (F(b1, 100), F(b2, 100)), F(b_hand, 100)
    # the page after checkpoint 1 shows a table on which the report names B, by 5 points or more
    if _over(*B, DEMO) - _over(*A, 1 - DEMO) < F(5, 100):
        return None
    s = _over(*B, h)
    if (1000 * s).denominator > 1:
        return None
    drop = A[0] - A[1]
    mix = (A[0] - s) / drop
    if mix.denominator > 20 or not F(1, 4) <= mix <= F(4, 5):
        return None
    slips = [
        1 - mix,                                    # wa_the_other_kind
        h, 1 - h,                                   # wa_same_mix_as_B
        (A[0] - (B[0] + B[1]) / 2) / drop,          # wa_plain_mean_of_B
        (A[0] - _over(*B, 1 - h)) / drop,           # wa_weights_of_B_exchanged
        s,                                          # wa_the_overall_share
        A[0] - s,                                   # wa_not_divided
        (A[0] - s) / (A[0] + A[1]),                 # wa_sign_slip
        mix / (1 - mix),                            # wa_handwritten_per_printed
        h + (A[0] - B[0]) / drop,                   # wa_as_if_both_drop_alike
        (A[0] - s) / (B[0] - B[1]),                 # wa_drop_of_B
        DEMO, 1 - DEMO, (A[0] + A[1]) / 2, (B[0] + B[1]) / 2,    # numbers on the page before
    ]
    lazy = [F(0), F(1), F(1, 2)] + EXAMPLES + [F(g, 100) for g in givens] + [1 - F(g, 100) for g in givens]
    if not _far(mix, slips + lazy):
        return None
    return {"A": [a1, a2], "B": [b1, b2], "b_hand": b_hand}


def _office(first: dict, a_hand: int, total: int, share: int) -> dict | None:
    """Checkpoint 3: the test of A, on which the report named B, and a day of the office, `share` in percent."""
    A, B = (tuple(F(v, 100) for v in first[k]) for k in "AB")
    if len({*first["A"], *first["B"], first["b_hand"], a_hand, share}) < 7 or total * share % 100:
        return None
    hand, w = total * share // 100, F(share, 100)
    s = {"A": _over(*A, F(a_hand, 100)), "B": _over(*B, F(first["b_hand"], 100))}
    if s["B"] - s["A"] < F(4, 100) or (1000 * s["A"]).denominator > 1 or not all(_far(v, EXAMPLES) for v in s.values()):
        return None
    ratio = F(min(hand, total - hand), max(hand, total - hand))
    ratio = ratio if hand < total - hand else 1 - ratio
    fair = {"A": _over(*A, w), "B": _over(*B, w)}
    for name, shares, other in (("A", A, "B"), ("B", B, "A")):
        slips = [
            (shares[0] + shares[1]) / 2,            # wa_plain_mean
            _over(*shares, 1 - w),                  # wa_kinds_exchanged
            s[name],                                # wa_the_report, wa_only_A_at_the_office, wa_only_B_at_the_office,
                                                    # wa_mix_of_the_test_of_A (its A), wa_mix_of_the_test_of_B (its B)
            _over(*shares, ratio),                  # wa_one_kind_over_the_other
            fair[other], s[other],                  # wa_programs_exchanged
            shares[0], shares[1],                   # wa_printed_only, wa_handwritten_only
            F(0), F(1), F(1, 2), w, 1 - w,
        ]
        if (1000 * fair[name]).denominator > 1 or not _far(fair[name], slips + EXAMPLES):
            return None
    return {"a_hand": a_hand, "office": [total - hand, hand]}


def _offices(first: dict, mostly: str) -> list:
    shares = (20, 25, 30, 35, 40) if mostly == "printed" else (60, 65, 70, 75, 80)
    every = (_office(first, *v) for v in product((50, 60, 70, 75, 80, 85), (200, 300, 400, 500), shares))
    return [d for d in every if d]


@cache
def _all_programs(steep: str) -> list:
    """Every pair of programs that fits, `steep` the one that loses more on handwriting, in an order of chance that is
    always the same: each index takes the next entry. An entry is a pair of programs with a test of B, so a pair can come
    back with another test: the 30 variants have 22 pairs."""
    every = (_programs(*v) for v in product(range(75, 100, 5), range(35, 85, 5), range(65, 95, 5), range(25, 80, 5), (15, 20, 25, 30, 35, 40)))
    found = [d for d in every if d and (d["A"][0] - d["A"][1] > d["B"][0] - d["B"][1]) == (steep == "A")]
    found = [d for d in found if _offices(d, "printed") and _offices(d, "handwritten")]
    drawn = [found[k] for k in np.random.default_rng(900).permutation(len(found))]
    return [d for d in drawn if _rounds_away(d)]        # after the draw, so that this rule moves no variant locked before it


def make(rng, index) -> dict:
    first = _all_programs(("A", "B")[index % 2])[index // 2]
    days = _offices(first, "handwritten" if index % 3 == 2 else "printed")
    return {**first, **days[int(rng.integers(len(days)))]}
