"""Variants of when-to-stop (F-011).

Two situations. A training run that is stopped by its validation loss (1 to 3), and an agent that may
take a pot of coins once (4):

1. a loss that falls, climbs and falls again, L(t) = (N - C t + B t^2 - t^3) / D over the epochs t. Its
   slope is -3 (t - valley)(t - hump) / D, so B = 3 (valley + hump) / 2 and C = 3 valley hump. Asked: the
   epochs of the valley and of the hump;
2. the same loss, for a run that ends after `T1` epochs and one that goes on to `T2`. Asked: the lowest
   loss of each;
3. another run, L(t) = a e^(-t/tau) + b t: what is not learned yet, plus overfitting. Asked: the best
   moment and the loss there;
4. V(t) = (c + r t) e^(-t/n), what the pot is worth after t seconds. Asked: the best moment, the worth
   there, and the start from which it is best not to wait at all.

In 2, every variant has both cases: the shorter run ends while the loss is above the valley, so its lowest
loss is in the valley; the longer one ends below the valley, so its lowest loss is at its end. (With one run
for each variant, an answer that forgets the end would pass wherever the valley wins.) The curve is as low
as in the valley again at `back` = hump + (hump - valley) / 2, so T1 < back < T2.

`mode`, by the index, is where the shorter run ends. Even, "climbing": between the valley and the hump. Odd,
"falling": behind the hump, where the loss falls once more but is still above the valley.

How the numbers stay exact. In 1 the turning points are whole epochs and the coefficients whole numbers; D
divides 10000, so the losses of 2 are short decimals. In 3, a = R b tau with a whole number R, so the best
moment is tau ln R and the loss there b tau (1 + ln R). In 4 the best moment is n - c/r, a short decimal, the
pot then holds r n coins, and r n is also the start from which it is best not to wait.

A part is drawn again until every wrong answer of its checkpoint misses by more than MARGIN in the field it
gets wrong; the rules are written out below, each with the name of the wrong answer it is there for. A field
is also never a number that somebody would try without thinking (`_lazy`): a number given on the page, 0, 1,
one half, or an example of how to type an answer (the form's own, and TYPED, those on the overview), with
either sign. The 30 variants are drawn together, in index order from one seed, so that they share as little
as possible. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants stay the same when one is edited or added.
"""

import math
from fractions import Fraction as F

import numpy as np

COUNT = 30
SEED = 20261226
MARGIN, FLOOR = 0.02, 0.005  # a wrong value misses by 2% of the right one, and by far more than the form's tolerance
TYPED = [7 / 3, 3 * math.log(2), math.exp(-2), 7.5]              # the examples of the overview
FORM = [2 / 3, 1 / 3, 1 / 8, math.sqrt(3) / 2, math.pi / 4]      # and the form's own

SCALES = (50, 100, 125, 200, 250, 400, 500, 1000)
STARTS = [F(n, 10) for n in range(12, 36)]                       # the loss at the start of the first run
RATIOS = range(6, 41)
TAUS = (4, 5, 6, 8, 10, 12)
CLIMBS = [F(n, 1000) for n in (10, 15, 20, 25, 30, 40, 50)]


def _near(x, y) -> bool:
    """Too close to tell a wrong value y from the right one x."""
    return abs(x - y) <= max(MARGIN * abs(x), FLOOR)


def _lazy(x, givens) -> bool:
    """Whether x is a number to try without thinking, up to a little more than the form's tolerance."""
    return any(abs(abs(x) - abs(g)) <= 1e-3 * (1 + abs(g)) for g in [*givens, 0, 1, 0.5, *TYPED, *FORM])


# ---- checkpoint 1: where the loss turns

def _turns() -> list[tuple[int, int]]:
    """The pairs (valley, hump) that will do."""
    out = []
    for lo in range(3, 15):
        for gap in (4, 6, 8, 10, 12):
            hi = lo + gap                       # an even gap keeps B whole
            if hi >= 3 * lo:
                continue                        # the hump stays below the start
            B, C = 3 * (lo + hi) // 2, 3 * lo * hi
            root = math.sqrt(B * B - C)
            wrong = [
                (hi, lo),                       # wa_min_and_max_swapped
                (B - root, B + root),           # wa_factor_forgotten: the slope of t^3 taken as t^2
                (0, lo + hi),                   # wa_linear_term_dropped
                (2 * lo, 2 * hi),               # wa_not_halved, in the quadratic formula
                (-lo, -hi),                     # wa_signs_of_the_roots
                ((lo + hi) / 2, (lo + hi) / 2),  # wa_slope_of_the_slope
            ]
            if any(_near(lo, a) and _near(hi, b) for a, b in wrong) or any(_near(lo, a) for a, _ in wrong):
                continue
            if _lazy(lo, [B, C]) or _lazy(hi, [B, C]):
                continue
            out.append((lo, hi))
    return out


# ---- checkpoint 2: the lowest loss of a run

def _runs(lo, hi, mode) -> list[dict]:
    """Every scale, start and pair of ends that will do for this valley and hump."""
    out, half = [], (hi - lo) // 2
    back = hi + half                            # as low as in the valley again
    B, C = 3 * (lo + hi) // 2, 3 * lo * hi
    ends = range(lo + 2, hi) if mode == "climbing" else range(hi + 1, back)
    for D in SCALES:
        if not F(1, 4) <= F((hi - lo) ** 3, 2 * D) <= 1:      # how far the hump is above the valley
            continue
        for start in STARTS:
            N = start * D
            if N.denominator != 1:
                continue
            loss = lambda t: (N - C * t + B * t * t - t**3) / D
            low, top = loss(lo), loss(hi)
            # a valley that the learner can see: the climb behind it is no less than a fifth of the fall before it
            if not F(1, 5) <= low <= F(3, 5) * start or start < top + F(1, 10) or 5 * (top - low) < start - low:
                continue
            for T2 in (back + 1, back + 2, back + 3):
                last = loss(T2)
                if not F(1, 10) <= last <= low - F(1, 10):    # below the valley, so that it can be seen
                    continue
                for T1 in ends:
                    first = loss(T1)
                    if first < low + F(1, 10):
                        continue
                    wrong = {
                        "wa_ignores_the_end": (low, low), "wa_end_of_the_run": (first, last),
                        "wa_hump_for_valley": (top, top), "wa_beyond_the_run": (last, last),
                        "wa_fall_from_the_start": (start - low, start - last), "wa_epoch_typed": (lo, T2),
                        "wa_not_divided": (low * D, last * D),
                    }
                    if any(_near(low, a) and _near(last, b) for a, b in wrong.values()):
                        continue
                    if any(_near(low, a) for a in (first, top, last, start - low)) or _near(last, start - last):
                        continue
                    if _lazy(low, [start, lo, hi, D, T1, T2]) or _lazy(last, [start, lo, hi, D, T1, T2]):
                        continue
                    out.append({"N": int(N), "D": D, "T1": T1, "T2": T2})
    return out


# ---- checkpoint 3: learning against overfitting

def _crossing(R) -> float:
    """The x > 0 with x e^x = R: the two parts are equal at t = tau x."""
    x = math.log(1 + R)                         # never below the x looked for, also for a small R
    for _ in range(50):
        x -= (x * math.exp(x) - R) / (math.exp(x) * (1 + x))
    return x


def _balance(tau, b, R) -> bool:
    a = R * b * tau
    if not F(4, 5) <= a <= 4 or (100 * a).denominator != 1:
        return False
    slope = float(b * tau)
    loss = lambda t: float(a) * math.exp(-t / tau) + float(b) * t
    t, low = tau * math.log(R), slope * (1 + math.log(R))
    if t > 40:
        return False
    wrong = [
        tau * _crossing(R),                     # wa_parts_equal
        tau * _crossing(R / tau),               # wa_only_one_part_differentiated: a / tau e^(-t / tau) = b t
        tau * math.log(R * tau),                # wa_no_inner_slope
        tau * math.log(R * tau * tau),          # wa_inner_slope_upside_down
        math.log(R),                            # wa_tau_forgotten
        -t,                                     # wa_logarithm_upside_down
        tau * math.log10(R),                    # wa_log_base_ten
    ]
    if any(_near(t, w) for w in wrong) or abs(t - round(t)) < 0.05:     # ..., wa_best_whole_epoch
        return False
    # wa_falling_part_only, wa_climbing_part_only, and the parts taken as equal
    if any(_near(low, w) for w in (slope, float(b) * t, loss(wrong[0]), 2 * slope)):
        return False
    givens = [float(a), tau, float(b), R]
    return not (_lazy(t, givens) or _lazy(low, givens))


# ---- checkpoint 4: wait or take it

def _pot(c, r, n) -> bool:
    t, full = n - F(c, r), r * n
    # no whole second, so a best whole second is a fifth of a second away or more: wa_best_whole_second
    if not F(1, 4) * n <= t <= F(17, 20) * n or t.denominator not in (2, 4, 5):
        return False
    worth = full * math.exp(-t / n)
    wrong = {
        "t": [n, n + F(c, r), full - c, n - c, 1 - F(c, r), -n - F(c, r)],
        # wa_forgot_the_start, wa_sign_slip, wa_not_divided_by_the_rate, wa_rate_forgotten, wa_no_inner_slope,
        # wa_inner_sign_lost
        "V": [full, (c + full) * math.exp(-1), c, r * t * math.exp(-t / n)],
        # wa_not_discounted, wa_forgot_the_start, wa_takes_it_at_once, wa_start_left_out
        "c0": [worth, n, r, r / math.expm1(1 / n), c + r],
        # wa_worth_of_this_pot, wa_rate_forgotten, ..., wa_one_whole_second, one second more in this pot
    }
    if any(_near(x, w) for x, k in ((t, "t"), (worth, "V"), (full, "c0")) for w in wrong[k]):
        return False
    return not any(_lazy(x, [c, r, n]) for x in (float(t), worth, full))


# ---- the 30 variants

def _all() -> list[dict]:
    rng = np.random.default_rng(SEED)
    pick = lambda things: things[int(rng.integers(len(things)))]
    used: dict = {}

    def fresh(kind, things, key=lambda t: t):
        """One of the things whose key has come up least so far."""
        count = lambda t: used.get((kind, key(t)), 0)
        least = min(map(count, things))
        chosen = pick([t for t in things if count(t) == least])
        used[(kind, key(chosen))] = least + 1
        return chosen

    runs = {(turn, mode): _runs(*turn, mode) for turn in _turns() for mode in ("climbing", "falling")}
    balances = [(tau, b, R) for tau in TAUS for b in CLIMBS for R in RATIOS if _balance(tau, b, R)]
    pots = [(c, r, n) for n in (4, 5, 6, 8, 10, 12, 15, 20) for r in range(2, 13) for c in range(3, 61) if _pot(c, r, n)]
    out = []
    for index in range(COUNT):
        mode = "climbing" if index % 2 == 0 else "falling"
        turn = fresh("turn", [t for (t, m), found in runs.items() if m == mode and found])
        lo, hi = turn
        run = pick(runs[turn, mode])
        tau = fresh("tau", TAUS)
        R = fresh("R", sorted({R for t, _, R in balances if t == tau}))
        b = fresh("b", [b for t, b, r in balances if (t, r) == (tau, R)])
        n = fresh("n", sorted({n for _, _, n in pots}))
        r = fresh("r", sorted({r for _, r, m in pots if m == n}))
        c = fresh("c", [c for c, s, m in pots if (s, m) == (r, n)])
        out.append({"mode": mode, "B": 3 * (lo + hi) // 2, "C": 3 * lo * hi, **run,
                    "a": float(R * b * tau), "tau": tau, "b": float(b), "c": c, "r": r, "n": n})
    return out


_DRAWN: list[dict] = []


def make(rng, index) -> dict:
    if not _DRAWN:
        _DRAWN.extend(_all())
    return _DRAWN[index]
