"""Variants of which-machine-pays (F-011).

What varies: how often the better and the worse machine pay (`better`, `worse`, in tenths); the run of pulls of
machine A, 1 for a pull that paid and 0 for one that did not, which starts with the win of checkpoint 1; and on how
many evenings out of 100 each of the three machines has the prize.

Modes, spread evenly: after the run machine A is probably the better one (even indices) or probably not (odd
ones); and the attendant opens the less likely of the two machines that he may open (`mode` "down": if he knows, the
player's machine becomes less likely) or the likelier one ("up": it becomes more likely with either attendant).

Tenths and whole percents make every answer a fraction. The pairs, the numbers of wins and the prizes are those on
which no wrong method and no lazy guess comes near a reference value; the rules are written out below, each naming
the wrong answer it is there for, and they are checked again on every variant. This file reads no other file of the
problem, so the variants stay the same when a reference or a wrong answer is edited or added.
"""
from fractions import Fraction as F

COUNT = 30
MARGIN = F(1, 100)   # a wrong value must miss by this share of the value, 100 times the form's tolerance
CLOSE = F(1, 200)    # for the last coin, whose slips all lie between the same two numbers
NEAR = F(1, 500)     # a number copied from a page, or guessed, by this one
HAIR = F(1, 1000)    # the last coin in machine A against `good`, which its brief shows: on variant 22 they are 0.5718
                     # and 0.5726, still over 5 times the tolerance apart; NEAR would throw that variant out
EXAMPLES = [F(3, 20), F(17, 20)]  # how to type a fraction, on the overview, and what is missing from it to 1

# (better, worse, wins, pulls), the machines in tenths. A is probably the better one after LIKELY, not after DOUBTFUL.
# No pair adds up to 1: there P(better | paid) is `better` itself, and the classic slip would pass.
LIKELY = [(7, 4, 3, 4), (5, 2, 3, 4), (6, 1, 2, 5), (8, 6, 4, 5), (4, 1, 2, 4), (9, 4, 3, 4), (5, 1, 2, 4), (7, 2, 2, 4),
          (5, 3, 3, 4), (6, 1, 2, 4), (9, 2, 3, 4), (7, 4, 3, 5), (4, 1, 2, 5), (7, 1, 2, 5), (8, 1, 2, 4)]
DOUBTFUL = [(8, 3, 2, 4), (7, 4, 2, 5), (9, 4, 3, 5), (8, 6, 3, 5), (6, 1, 1, 4), (9, 2, 2, 4), (7, 4, 1, 4), (9, 5, 2, 4),
            (8, 5, 1, 4), (7, 4, 2, 4), (9, 4, 2, 4), (7, 5, 1, 4), (8, 6, 2, 4), (7, 1, 1, 4), (8, 6, 2, 5)]


def _far(value: F, others, margin=MARGIN) -> bool:
    return all(abs(value - o) > margin * abs(value) for o in others)


def _clear(value: F, wrong, givens, margin=MARGIN) -> bool:
    """`value` is away from the wrong values, and from what somebody types without working: 0, 1, a half, a
    quarter, a given number, or what is missing from it to 1."""
    lazy = [F(0), F(1), F(1, 2), F(1, 4), F(3, 4), *EXAMPLES, *givens, *(1 - g for g in givens)]
    return _far(value, wrong, margin) and _far(value, lazy, NEAR)


def _one_pull(a: F, b: F) -> bool:
    """Checkpoint 1."""
    good, again, half = a / (a + b), (a * a + b * b) / (a + b), (a + b) / 2
    # wa_wrong_way_round: a; wa_better_for_sure: 1; wa_unmoved: 1/2 and the mean; wa_joint: a/2; wa_odds: a/b; then
    # the worse machine
    ok = _clear(good, [a, a / 2, a / b, 1 - good, b, half, a - b], [a, b])
    # wa_better_for_sure: a; wa_unmoved, wa_back_to_the_start: the mean; wa_one_path: good * a; wa_joint: not divided by
    # P(paid); wa_plain_product: a * a; wa_wrong_way_round: a in place of good; wa_odds: a/b in place of it; `good` itself
    slips = [a, half, good * a, (1 - good) * b, half * again, a * a, a * a + (1 - a) * b, a / b * a, good, half * half, 1 - again]
    return ok and _clear(again, slips, [a, b])


def _run(a: F, b: F, run: list, a_is_better: bool) -> bool:
    """Checkpoints 2 and 3: a run of pulls of machine A, then the last coin."""
    n, wins = len(run), sum(run)
    losses = n - wins
    x, y = a**wins * (1 - a)**losses, b**wins * (1 - b)**losses
    good = x / (x + y)
    # clearly on one side of a half, and never so sure that the bars of the page after cannot be read
    if not (F(56, 100) <= good <= F(92, 100) if a_is_better else F(8, 100) <= good <= F(44, 100)):
        return False
    if good.denominator > 1000:
        return False
    win, loss = a / (a + b), (1 - a) / (2 - a - b)
    believed = [
        a**wins / (a**wins + b**wins),              # wa_losses_forgotten
        (1 - a)**losses / ((1 - a)**losses + (1 - b)**losses),
        F(wins, n), F(losses, n),                   # wa_share_of_wins
        win,                                        # wa_only_the_first_pull: still the answer of checkpoint 1
        win * x / (win * x + (1 - win) * y),        # wa_first_pull_twice: starts from it, and counts the win again
        x / a / (x / a + y / b),                    # wa_first_pull_left_out
        win if run[-1] else loss,                   # wa_only_the_last_pull
        (wins * win + losses * loss) / n,           # wa_mean_of_the_pulls
    ]
    # then the worse machine, wa_joint, the odds, a and b
    if not _clear(good, [*believed, 1 - good, x, x / 2, x / y, a, b], [a, b]):
        return False
    pays = lambda g: g * a + (1 - g) * b            # a machine that is the better one with probability g
    tried, other = pays(good), pays(1 - good)
    slips = [
        a, b, pays(F(1, 2)),                        # wa_good_machine_for_sure; wa_b_never_pulled
        good * a, (1 - good) * b, (1 - good) * a, good * b,   # wa_one_path
        1 - tried, 1 - other, 1 - good,             # wa_what_is_left_over
        F(wins, n), F(losses, n),                   # wa_share_of_wins: A pays as often as it has paid so far
    ]
    # wa_machine_a_for_both and wa_swapped: the other machine; wa_back_to_checkpoint_1: believes `win`
    return (_clear(tried, [other, *slips, *(pays(g) for g in believed)], [a, b], CLOSE) and _far(tried, [good], HAIR)
            and _clear(other, [tried, good, *slips, *(pays(1 - g) for g in believed)], [a, b], CLOSE))


def _prizes(mode: str) -> list:
    """Checkpoint 4: on how many evenings of 100 each machine has the prize, all that are fit for it."""
    out = []
    for p1 in range(20, 61, 5):
        for p2 in range(10, 61, 5):
            p3 = 100 - p1 - p2
            if p3 < 10 or len({p1, p2, p3}) < 3 or (p2 > p3) != (mode == "down"):
                continue
            x, y, z = (F(v, 100) for v in (p1, p2, p3))
            knows, blind = x / 2 / (x / 2 + y), x / (x + y)
            # wa_same_for_both and wa_same_for_both_knowing: the other one; wa_unmoved, wa_my_machine_unmoved and
            # wa_accidents_kept: x; wa_famous_answer: 1/3, 2/3; wa_fifty_fifty: 1/2, among the lazy values;
            # wa_second_machine: 1 minus each; wa_joint: x/2; wa_shared_out_evenly: x + z/2; all of the third machine's
            # share to the first: x + z
            slips = [1 - knows, 1 - blind, F(1, 3), F(2, 3), x, x / 2, x + z / 2, x + z, x / 2 / y, x / y, y / 2, x * y]
            if _clear(knows, [blind, *slips], [x, y, z]) and _clear(blind, [knows, *slips], [x, y, z]):
                out.append([p1, p2, p3])
    return out


def make(rng, index) -> dict:
    a, b, wins, pulls = (DOUBTFUL if index % 2 else LIKELY)[index // 2 % 15]
    x, y = F(a, 10), F(b, 10)
    if not _one_pull(x, y):
        raise ValueError(f"the pair {a}, {b} lets a wrong answer of checkpoint 1 pass")
    rest = [1] * (wins - 1) + [0] * (pulls - wins)
    for _ in range(200):                            # the first pull paid; the order of the others is drawn
        run = [1] + [int(v) for v in rng.permutation(rest)]
        if _run(x, y, run, index % 2 == 0):
            break
    else:
        raise ValueError(f"{wins} wins in {pulls} pulls with {a}, {b} let a wrong answer of checkpoint 2 pass")
    mode = ("down", "up")[index // 2 % 2]
    prizes = _prizes(mode)                          # more than 20 for each mode; 7 steps on, so no two are the same
    return {"better": a / 10, "worse": b / 10, "run": run, "prize": prizes[7 * (index // 4 * 2 + index % 2) % len(prizes)], "mode": mode}
