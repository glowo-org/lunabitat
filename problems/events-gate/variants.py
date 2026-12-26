"""Variants of events-gate (F-011): one test for language models per attempt, and two models that took it.

    n, leaked, hard, hard_leaked    checkpoint 1: the questions of the test, how many have leaked, how many are hard, how
                                    many are both
    after_leaked, after_clean       checkpoint 1: how often the follow-up has leaked, in percent, after a question that
                                    has leaked and after one that has not
    right, right_leaked             checkpoint 2: how many questions model A gets right, and how many of these have leaked
    b_leaked, b_clean               checkpoints 3 and 4: the scores of model B on the leaked questions and on the others, in
                                    percent. Checkpoint 4 shows A's two scores too; figures.py works them out, and by then
                                    the learner has found them in checkpoint 2

Modes, spread evenly: the makers of the test write its shares in percent (even indices, `mode` "percent", n = 100) or
count its questions (odd ones, "counts"); on the clean questions, those that have not leaked, B is the better model or A is
(pairs of indices in turn).

Every given is a whole percent or a whole number of questions, and so are the two scores of A. Every answer is a
short decimal or a fraction.

The 30 variants are drawn together, in index order from one fixed seed, so that no two share the scores of A, the
scores of B or an answer of checkpoint 1. A draw is kept only when no wrong method and no lazy guess comes near a
reference value; the rules are written out below, each naming the wrong answer it is there for. This file reads no other
file, so the variants stay the same when a reference or a wrong answer is edited or added.
"""
from fractions import Fraction as F

import numpy as np

COUNT = 30
SEED = 20261226
MARGIN = F(1, 100)   # a wrong value must miss by this share of the value, 100 times the form's tolerance
NEAR = F(1, 500)     # a number copied from a page, or guessed, by this one
EXAMPLES = [F(4, 7), F(3, 7)]                     # how to type a fraction, on the overview, and what is missing from it to 1

# How many questions have leaked, for each pair of indices: in percent, then as (leaked, n). Both groups of questions must
# hold a whole number of right answers for scores of A in whole percent, so with 20 or 40% leaked these scores end in 0
# or 5. Few variants have that, and no score of A comes more than SAME times: 0.9 is no good guess.
PERCENT = (25, 20, 40, 25, 40, 20, 25, 25, 40, 20, 25, 40, 25, 20, 25)
COUNTS = [(50, 200), (150, 500), (75, 250), (200, 500), (125, 500), (150, 400), (50, 250), (175, 500), (75, 250), (150, 500),
          (75, 500), (200, 500), (75, 200), (175, 500), (150, 400)]
SAME = 3
# Rates of the follow-ups after a question that has not leaked. The practice problems of the block use none of these beside a
# cause (their rates without the cause are 2 to 6, 8, 10, 12, 15, 20 and 25%), so no path of checkpoint 1 is one of theirs.
AFTER_CLEAN = (7, 9, 11, 13, 14, 16, 17, 18, 19, 21, 22, 23)
AFTER_LEAKED = tuple(range(46, 80))
# (one event, another, both) in percent, from the tables of one-token-at-a-time, as far as a leaked share can meet them
PRACTICE = [(25, 32, 4), (30, 59, 11), (36, 25, 19), (39, 40, 28), (50, 40, 22), (30, 35, 19), (30, 42, 19), (33, 30, 13), (35, 24, 18),
            (37, 30, 17), (40, 48, 17), (40, 55, 19), (44, 20, 14), (54, 25, 13), (54, 30, 13), (60, 25, 19)]
MACHINES = [(80, 30), (80, 50), (80, 60), (90, 40), (90, 50)]    # the pairs of which-machine-pays that two scores could meet


def _far(value: F, others, margin=MARGIN) -> bool:
    return all(abs(value - o) > margin * abs(value) for o in others)


def _clear(value: F, wrong, givens) -> bool:
    """`value` is away from the wrong values, and from what somebody types without working: 0, 1, a half, a third, a
    quarter, a number of the page (`givens`, as shares) or what is missing from it to 1, also with a slipped point."""
    lazy = [F(0), F(1), F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), *EXAMPLES]
    lazy += [v * scale for g in givens for v in (g, 1 - g) for scale in (F(1, 10), 1, 10)]
    return 0 < value < 1 and _far(value, wrong) and _far(value, lazy, NEAR)


def _shares(n, *numbers) -> list:
    """The numbers of a page as shares: of the test, and read as a percent whatever they are."""
    return [F(v, n) for v in numbers] + [F(v, 100) for v in numbers]


def _marks(n, leaked, hard, both) -> F | None:
    """Checkpoint 1, `neither`."""
    if both > min(leaked, hard) - n // 25 or both < n // 25:
        return None
    if any({F(100 * leaked, n), F(100 * hard, n)} == {F(a), F(b)} and F(100 * both, n) == c for a, b, c in PRACTICE):
        return None
    a, b, c = F(leaked, n), F(hard, n), F(both, n)
    neither = 1 - (a + b - c)
    if not F(28, 100) <= neither <= F(62, 100):
        return None
    slips = [
        1 - a - b,                # wa_overlap_counted_twice
        1 - a - b - c,            # wa_three_groups: "both" taken for a third group beside the other two
        (1 - a) * (1 - b),        # wa_marks_multiplied
        1 - c,                    # wa_not_both
        1 - neither,              # wa_at_least_one_mark
        1 - (a + b - 2 * c),      # wa_both_marks_left_out: the questions with exactly one mark taken away
        a + b - 2 * c, a + b,     # the questions with one mark, and the plain sum
        1 - a, 1 - b,             # one mark forgotten
        a - c, b - c,
    ]
    return neither if _clear(neither, slips, _shares(n, leaked, hard, both)) else None


def _follow_up(a: F, u: F, m: F, page: list) -> F | None:
    """Checkpoint 1, `some`: a question has leaked with a, its follow-up with u after a leak and with m after none."""
    some = 1 - (1 - a) * (1 - m)
    each = a * u + (1 - a) * m    # how many follow-ups have leaked, all together
    slips = [
        1 - (1 - a)**2,                      # wa_same_chance_twice
        1 - (1 - a) * (1 - u),               # wa_rates_swapped
        1 - (1 - a) * (1 - each),            # wa_follow_up_on_its_own: the overall share of follow-ups, as if independent
        a + each,                            # wa_two_leaks_counted_twice
        a + m, a + u, a + u + m,             # wa_added
        a * (1 - u) + (1 - a) * m,           # wa_exactly_one
        a * u, 1 - a * u,                    # wa_both_leaked, and what is left of it
        1 - some,                            # wa_none
        each, u, m, (u + m) / 2,             # wa_question_forgotten
        1 - (1 - a) * (1 - u) * (1 - m),     # wa_every_rate_multiplied
        a * u + (1 - a) * (1 - m),
    ]
    return some if _clear(some, slips, [*page, u, m]) else None


def _scores(n, leaked, right, right_leaked) -> tuple | None:
    """Checkpoint 2: the two scores of A."""
    a, r, j = F(leaked, n), F(right, n), F(right_leaked, n)
    on, off = j / a, (r - j) / (1 - a)
    page = _shares(n, leaked, right, right_leaked)
    # wa_not_divided: j; wa_wrong_way: j/r; wa_one_score: r; wa_swapped: the other one; then the wrong answers' shares, the leaked
    # questions that A gets wrong, and leaked over right
    if not _clear(on, [j, j / r, r, off, 1 - on, a - j, a / r, r * a], page):
        return None
    slips = [
        r - j,                    # wa_not_divided
        (r - j) / r,              # wa_wrong_way
        r, on,                    # wa_one_score, wa_swapped
        r / (1 - a),              # wa_leaked_not_taken_out
        (r - a) / (1 - a),        # wa_every_leak_right: all the leaked questions taken away from the right answers
        (r - j) / (1 - j),        # wa_divided_by_what_is_left_of_both
        2 * r - on,               # wa_plain_mean: as if the score were the mean of the two
        1 - on, 1 - off, (r - j) / a, 1 - j,
    ]
    return (on, off) if _clear(off, slips, page) else None


def _causes(a: F, h: F, c: F, a_scores: tuple) -> tuple | None:
    """Checkpoint 3: how likely a leak is after a right and after a wrong answer of B."""
    def posterior(x, y):
        return a * x / (a * x + (1 - a) * y)
    good, bad = posterior(h, c), posterior(1 - h, 1 - c)
    if not F(3, 100) <= bad <= F(20, 100) or good < F(5, 4) * a or bad > F(3, 4) * a:
        return None
    if good.denominator > 1000 or bad.denominator > 1000:
        return None
    on, off = a_scores
    # wa_forward: h; wa_joint: a h; wa_unmoved: a; wa_equal_groups; wa_odds; wa_clean_instead: 1 - good; wa_model_a: A's scores;
    # wa_leaked_for_sure: 1, among the lazy values; and all the right answers of B
    slips = [h, a * h, a, h / (h + c), a * h / ((1 - a) * c), 1 - good, posterior(on, off), a * h + (1 - a) * c, a * h / c, bad]
    if not _clear(good, slips, [a, h, c]):
        return None
    # the same, for the wrong answers; and wa_left_over: 1 - good; wa_same_total_twice: divided by all the right answers of B
    slips = [1 - h, a * (1 - h), a, (1 - h) / (2 - h - c), a * (1 - h) / ((1 - a) * (1 - c)), 1 - bad, posterior(1 - on, 1 - off),
             1 - good, a * (1 - h) + (1 - a) * (1 - c), 1 - c, good, a * (1 - h) / (a * h + (1 - a) * c), 1 - a * h, a - a * h / (a * h + (1 - a) * c)]
    return (good, bad) if _clear(bad, slips, [a, h, c]) else None


def _two_models(a: F, a_scores: tuple, h: F, c: F) -> tuple | None:
    """Checkpoint 4: both models right, and B right where A is."""
    on, off = a_scores
    r, s = a * on + (1 - a) * off, a * h + (1 - a) * c                 # the scores of A and of B on the whole test
    both = a * on * h + (1 - a) * off * c
    second = both / r
    if (100000 * both).denominator > 1 or second.denominator > 5000:   # five decimals at most on the page after
        return None
    # the short product is clearly too small, and a right answer of A clearly good news about B
    if both < F(104, 100) * r * s:
        return None
    page = [a, on, off, h, c]
    slips = [
        r * s,                                                 # wa_scores_multiplied
        (on + off) * (h + c) / 4,                              # wa_means_multiplied: each model's plain mean of its two scores
        (on * h + off * c) / 2, on * h + off * c,              # wa_equal_groups, wa_groups_not_weighed
        a * on * h, (1 - a) * off * c, on * h, off * c,        # wa_leaked_only
        a * on * a * h + (1 - a) * off * (1 - a) * c,          # wa_shares_multiplied: the share of the group counted twice
        r + s - both, 1 - both, r, s, (r + s) / 2,             # wa_at_least_one
        second, both / s,                                      # not divided by r is right here, and wrong below
        r + s - 1,
    ]
    if not _clear(both, slips, page):
        return None
    w, v = a * on / r, a * h / s                                # a leak, after a right answer of A and after one of B
    mix = lambda x: x * h + (1 - x) * c
    slips = [
        s,                                                     # wa_scores_multiplied, wa_only_b
        both, both / s,                                        # wa_joint, wa_wrong_way
        h, c, mix(F(1, 2)),                                    # wa_leaked_for_sure, wa_equal_groups
        mix(v), mix(on), mix(on / (on + off)),                 # wa_leak_after_b: checkpoint 3's number; other wrong weights
        w * on + (1 - w) * off,                                # wa_model_a_again
        w * h, w, w * on * h + (1 - w) * off * c,              # wa_leaked_only, the leak itself, wa_right_answer_counted_twice
        r, r * s, 1 - second,
    ]
    return (both, second) if _clear(second, slips, page) else None


def _draw(rng, index: int, seen: set) -> dict:
    pick = lambda items: items[int(rng.integers(len(items)))]
    mode = ("percent", "counts")[index % 2]
    leaked, n = (PERCENT[index // 2], 100) if mode == "percent" else COUNTS[index // 2]
    a, whole = F(leaked, n), (lambda v: v.denominator == 1)
    while True:
        # checkpoint 2, from A's scores in percent: both groups give a whole number of right answers
        on, off = int(rng.integers(72, 97)), int(rng.integers(28, 67))
        counted = F(leaked * on, 100), F((n - leaked) * off, 100)
        if not all(map(whole, counted)) or on - off < 18 or (on, off) in MACHINES:    # the leak must matter
            continue
        right_leaked, right = int(counted[0]), int(sum(counted))
        a_scores = _scores(n, leaked, right, right_leaked)
        if a_scores is None or ("A", on, off) in seen or {("on", on, SAME), ("off", off, SAME)} & seen:
            continue
        # checkpoints 3 and 4
        h, c = int(rng.integers(72, 97)), int(rng.integers(28, 67))
        if h - c < 18 or (h, c) in MACHINES or abs(h - on) < 2 or abs(c - off) < 4 or (c > off) != (index // 2 % 2 == 0):
            continue
        if ("B", h, c) in seen or _causes(a, F(h, 100), F(c, 100), a_scores) is None or _two_models(a, a_scores, F(h, 100), F(c, 100)) is None:
            continue
        # checkpoint 1
        for _ in range(400):
            hard = int(rng.integers(n // 4, 11 * n // 20))
            both = int(rng.integers(n // 25, max(leaked, n // 25 + 1)))
            neither = _marks(n, leaked, hard, both)
            u, m = pick(AFTER_LEAKED), pick(AFTER_CLEAN)
            some = neither and _follow_up(a, F(u, 100), F(m, 100), _shares(n, leaked, hard, both))
            # `neither` is no number about the follow-ups, the two answers differ, and none of them is a score of A
            others = [F(v, 100) for v in (u, 100 - u, m, 100 - m, on, off)]
            if (some and _far(neither, [some, *others]) and _far(some, others[4:])
                    and not {("neither", neither), ("some", some)} & seen):
                break
        else:
            continue
        # in a count, the learner should not meet a number twice in two roles
        if len({leaked, hard, both, right, right_leaked}) < 5:
            continue
        for name, score in (("on", on), ("off", off)):
            seen.add((name, score, 1 + sum((name, score, k) in seen for k in range(1, SAME))))
        seen |= {("A", on, off), ("B", h, c), ("neither", neither), ("some", some)}
        return {"mode": mode, "n": n, "leaked": leaked, "hard": hard, "hard_leaked": both, "after_leaked": u, "after_clean": m,
                "right": right, "right_leaked": right_leaked, "b_leaked": h, "b_clean": c}


_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together (see the docstring), so `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [_draw(draw, i, seen) for i in range(COUNT)]
    return _ALL[index]
