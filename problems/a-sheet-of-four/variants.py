"""Variants of a-sheet-of-four (F-011).

One generator per variant: `good` of `of` pictures are good, the same chance p in all four checkpoints. What varies
beside it: the word on the poster, how many good pictures a sheet shall have (`k`, 1 to 3, by index, 2 in every second
variant), which picture is the first good one (`n`, 3 or 4, and always 3 when k is 1: with k = 1 and n = 4, the page
after checkpoint 1 prints the answer of checkpoint 2), how many pictures the shop makes at the most (`limit`, 3 or 4),
and the price of a sheet in cents (`price`, a multiple of 4, so that a quarter of it is a whole number).

p has two decimals, so checkpoints 1 to 3 have exact decimals of at most 8 digits; checkpoint 4 is a fraction.

A variant is drawn again until no wrong method and no lazy guess comes near an answer. The rules are written out below,
each naming the wrong answer it is there for. This file reads no other file of the problem, so the variants stay the
same when a reference or a wrong answer is edited or added.
"""
from fractions import Fraction as F
from math import ceil, comb

COUNT = 30
NEAR = F(1, 1000)      # a wrong chance must miss by this much, about 8 times the form's tolerance
NEAR_PART = F(1, 200)  # a wrong average or price by this part of the answer, more than 25 times the tolerance

WORDS = ["COFFEE", "SUMMER", "GARDEN", "MUSIC", "BAKERY", "HOLIDAY"]
# not 1/2, where good and bad are the same, and not 1/4 or 1/5: there 4p is 1 or 1 - p, and wrong products come out right
CHANCES = [(a, 20) for a in (3, 6, 7, 8, 9, 11, 12)] + [(a, 25) for a in (4, 6, 7, 8, 9, 11, 12, 13, 14)]

# Numbers that stand on the pages as examples: 3*0.5^2 and 3/8 on the overview, and the averages of the six
# customers on the brief of checkpoint 3 (limit 3: 11 pictures, limit 4: 14 pictures)
EXAMPLES = [F(3, 4), F(3, 8), F(11, 6), F(14, 6)]


def _clear(value: F, wrong, near) -> bool:
    return all(abs(value - w) >= near for w in wrong)


def _sheet(p: F, k: int) -> F | None:
    """Checkpoint 1: exactly k good ones on a sheet of four."""
    q, ways = 1 - p, comb(4, k)
    of = lambda i: comb(4, i) * p**i * q ** (4 - i)
    v = of(k)
    wrong = [
        p**k * q ** (4 - k),                         # wa_one_order
        ways * p**k,                                 # wa_no_misses
        p**k, q ** (4 - k),                          # wa_only_the_good_ones
        F(k, 4),                                     # wa_share_of_four
        sum(of(i) for i in range(k, 5)),             # wa_at_least
        sum(of(i) for i in range(k + 1)),            # wa_at_most
        *(of(i) for i in range(5) if i != k),        # another number of good ones
        24 * p**k * q ** (4 - k),                    # wa_all_orders_of_four
        k * p + (4 - k) * q, k * p,                  # wa_added
        4 * p,                                       # wa_good_ones_on_average
        F(ways, 16),                                 # wa_every_sheet_alike
        k * p**k, 1 - v, 1 - q**4, F(1, 5),
    ]
    if k != 2:  # with two good and two bad ones it makes no difference which is which; checkpoint 2 catches it there
        wrong.append(ways * q**k * p ** (4 - k))
    return v if _clear(v, wrong + _givens(p) + EXAMPLES, NEAR) else None


def _first(p: F, n: int) -> F | None:
    """Checkpoint 2: the n-th picture is the first good one."""
    q = 1 - p
    v = q ** (n - 1) * p
    wrong = [
        p,                                           # wa_forgets_what_came_before
        n * v,                                       # wa_any_order
        p**n,                                        # wa_all_good
        q**n * p, q ** (n - 2) * p,                  # wa_one_bad_too_many, wa_one_bad_too_few
        p ** (n - 1) * q,                            # wa_good_and_bad_swapped
        q ** (n - 1), q**n,                          # wa_not_yet, wa_none_good
        1 - q**n,                                    # wa_by_then
        F(1, n), n * p, (n - 1) * q + p, ((n - 1) * q + p) / n,  # wa_added
        1 - v,
    ]
    return v if _clear(v, wrong + _givens(p) + EXAMPLES, NEAR) else None


def _average(p: F, limit: int) -> F | None:
    """Checkpoint 3: how many pictures are made on average, with a limit."""
    q = 1 - p
    early = sum((i * q ** (i - 1) * p for i in range(1, limit)), F(0))  # the customers who stop before the limit
    v = early + limit * q ** (limit - 1)
    found = early + limit * q ** (limit - 1) * p
    wrong = [
        1 / p,                                       # wa_without_limit
        F(limit + 1, 2),                             # wa_middle
        found,                                       # wa_last_only_if_good
        early + limit * q**limit,                    # wa_last_only_if_bad
        found / (1 - q**limit),                      # wa_only_customers_with_a_good_one
        F(limit), limit * p, limit * q,              # wa_always_the_limit, wa_good_ones_counted
        v * q, v - 1, v * p, v + 1,                  # wa_bad_ones_counted, wa_one_picture_too_few
        early,                                       # wa_limit_left_out
        sum((q**i for i in range(limit - 1)), F(0)), sum((q**i for i in range(limit + 1)), F(0)),  # wa_limit_one_less, wa_limit_one_more
        F(round(v)),                                 # wa_rounded
    ]
    return v if _clear(v, wrong + _givens(p) + EXAMPLES, NEAR_PART * v) else None


def _cost(p: F, price: int, sheet: F, average: F) -> F | None:
    """Checkpoint 4: what whole sheets cost until one has a good picture."""
    q, s = 1 - p, F(price)
    v = s / (1 - q**4)
    wrong = [
        s / (4 * p),                                 # wa_sheet_as_four_singles
        s * ceil(1 / (4 * p)),                       # wa_singles_rounded_up
        s / p, s / 4 * average, s * average,         # wa_picture_as_the_try, wa_average_with_limit
        s, 2 * s, s / 4, 4 * s,                      # wa_one_sheet
        s * (1 - q**4),                              # wa_times
        1 / (1 - q**4),                              # wa_sheets_not_cents
        s / q**4, s / p**4,                          # wa_chance_of_no_good_one, wa_all_four_good
        s / (4 * p * q**3),                          # wa_exactly_one_good
        s / (1 - p**4),                              # wa_not_all_good
        s / (1 - q**3), s / (1 - q**5), s / sheet,
    ]
    # and wa_rounded_to_cents: the answer is no whole number of cents, nor close to one
    return v if _clear(v, wrong + _givens(p), NEAR_PART * v) and abs(v - round(v)) >= F(1, 20) else None


def _givens(p: F) -> list[F]:
    """What somebody types without a thought: the chance, its rest, 0, 1 and simple parts."""
    return [F(0), F(1), F(1, 2), F(1, 4), F(3, 4), F(1, 3), F(1, 16), p, 1 - p]


def make(rng, index) -> dict:
    k = (2, 1, 2, 3)[index % 4]  # two good ones most often: only there it is not enough to say "four places"
    n = 3 if k == 1 else 3 + (index // 4) % 2
    limit = 3 + (index // 8) % 2
    start = index + 3 * (index // 9)  # the chances take turns: no two variants ask the same, and no chance comes more than three times
    for turn in range(100 * len(CHANCES)):
        good, of = CHANCES[(start + turn) % len(CHANCES)]
        price = 4 * int(rng.integers(2, 11))  # 8 to 40 cents
        word = WORDS[int(rng.integers(len(WORDS)))]
        p = F(good, of)
        sheet, first, average = _sheet(p, k), _first(p, n), _average(p, limit)
        # `is None`, since no answer is 0; and the first two are chances about one generator: they must not be one number
        if sheet is None or first is None or average is None or abs(sheet - first) < NEAR:
            continue
        # the page after checkpoint 1 prints the chance of one single sheet, before checkpoint 2 is asked
        if abs(first - p**k * (1 - p) ** (4 - k)) < NEAR:
            continue
        if _cost(p, price, sheet, average) is None:
            continue
        return {"word": word, "good": good, "of": of, "k": k, "n": n, "limit": limit, "price": price}
    raise ValueError("no variant keeps every wrong answer out")
