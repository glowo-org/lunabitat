"""Variants of when-both-cameras-miss (F-011).

What varies. Checkpoint 1: the log of a crossing, `log` = {n, a, b, both}: how many pedestrians it holds, how many
camera A missed, how many B missed, and how many both missed. Checkpoints 2 to 4, another crossing, in percent: how
many of the pedestrians cross in fog (`fog`), what A misses in fog and in clear air (`a_fog`, `a_clear`), the same for
B, and what the heat sensor misses in any weather (`heat`).

Modes, spread evenly: in fog B is the better camera (even indices) or A is (odd ones); in the log A misses more
pedestrians than B or fewer (pairs of indices in turn); 10, 20, 25, 15 or 30% of the pedestrians cross in fog (index
modulo 5).

Everything is a whole number of pedestrians or a whole percent, so every answer is a fraction or a short decimal. In
checkpoint 4 the heat sensor misses more pedestrians than camera A when each stands alone, and still A with the sensor
misses fewer than three cameras like A.

The logs and the rates come from fixed lists on which no wrong method and no lazy guess comes near a reference value;
the rules are written out below, each naming the wrong answer it is there for. This file reads no other file of the problem, so
the variants stay the same when a reference or a wrong answer is edited or added.
"""
from fractions import Fraction as F

COUNT = 30
MARGIN = F(1, 100)   # a wrong value must miss by this share of the value, 100 times the form's tolerance
NEAR = F(1, 500)     # a slip that changes little by its nature, and a number copied from a page, by this one
# numbers of the overview: 100 pedestrians, 10 missed by each camera, 1 or 8 by both, and how to type a fraction
EXAMPLES = [F(1), F(8), F(10), F(9), F(2), F(1, 10), F(1, 100), F(8, 100), F(8, 10), F(9, 10), F(3, 20), F(17, 20)]
WORLDS = (20, 60, 5, 50, 10)  # the example of worlds-that-fit: fog, A in fog and in clear air, B in fog and in clear air


def _far(value: F, others, margin=MARGIN) -> bool:
    return all(abs(value - o) > margin * abs(value) for o in others)


def _clear(value: F, wrong, givens) -> bool:
    """`value` is away from the wrong values, and from what somebody types without working: 0, 1, a half, a third, a quarter, a
    number of a page or what is missing from it to 100%, each as a share, as a percent or as a count in 1,000."""
    lazy = [F(0), F(1), F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), *EXAMPLES]
    lazy += [v * scale for g in givens for v in (g, 1 - g) for scale in (1, 100, 1000)]
    return _far(value, wrong) and _far(value, lazy, NEAR)


def _log_fits(n, a, b, both) -> bool:
    """Checkpoint 1: whether this log is fit for it. Of n pedestrians A missed a, B missed b, and both missed `both`."""
    expected, given = F(a * b, n), F(both, a)
    # a whole number expected, and at least three times as many in the log; a share that is quick to type
    if a == b or expected.denominator > 1 or expected < 4 or both < 3 * expected or both > F(7, 10) * min(a, b):
        return False
    if not all(F(6, 100) <= F(v, n) <= F(1, 5) for v in (a, b)) or given.denominator > 25:
        return False
    only_a, only_b = a - both, b - both
    # wa_share_of_all: both/n; wa_wrong_way: both/b; wa_total_too_small: both/only_a; wa_unmoved: b/n; then the share that B
    # missed of those A saw, the share that B saw, and wa_out_of_all_misses
    slips = [F(both, n), F(both, b), F(both, only_a), F(b, n), F(only_b, n - a), 1 - given, F(both, a + b - both), F(a, n)]
    if not _clear(given, slips, []):
        return False
    # wa_log_count: both; wa_total_too_small: the two totals without the last cell; wa_share_of_the_seen: the share that B missed
    # of those A saw; wa_share_not_count: a share of n; then the mean of the totals, a cell times a total, and every cell and total
    slips = [F(only_a * only_b, n), F(a * only_b, n - a), expected / n, F(a + b, 2), F(a * both, n), F(b * both, n), a - expected]
    return _clear(expected, [*slips, *(F(v) for v in (n, a, b, both, only_a, only_b, n - a - b + both, n - a, n - b))], [])


def _rates(fog, qa, ra, qb, rb, heat) -> bool:
    """Checkpoints 2 to 4: whether these percentages are fit for them. q is what a camera misses in fog, r in clear air."""
    if len({fog, qa, ra, qb, heat}) < 5 or rb in (fog, heat, ra) or (fog, qa, ra, qb, rb) == WORLDS:
        return False  # no two numbers of a table alike: a number must say where it comes from
    givens = [F(v, 100) for v in (fog, qa, ra, qb, rb, heat)]
    f, qa, ra, qb, rb, s = givens
    c = 1 - f
    a, b = f * qa + c * ra, f * qb + c * rb             # what each camera misses of all pedestrians
    both, naive = f * qa * qb + c * ra * rb, a * b

    # checkpoint 2: most of the pedestrians that both miss cross in fog, and the short product is far too small
    if f * qa * qb < F(3, 4) * both or both < F(3, 2) * naive:
        return False
    # wa_multiplied_overall_rates: naive; wa_plain_mean_of_weathers; wa_fog_only; wa_weather_counted_twice; for sure in fog:
    # qa * qb; wa_weather_forgotten; wa_at_least_one; wa_added; wa_not_per_thousand
    slips = [naive, (qa * qb + ra * rb) / 2, f * qa * qb, c * ra * rb, f * f * qa * qb + c * c * ra * rb, qa * qb, qa * qb + ra * rb, a + b - both, a + b, a, b, both / 1000]
    if not _clear(1000 * both, [1000 * v for v in slips], givens):
        return False
    # wa_same_for_both: both; wa_plain_mean_of_weathers: the means of each camera's two rates; wa_fog_only;
    # wa_at_least_one; wa_added; wa_not_per_thousand
    slips = [both, (qa + ra) * (qb + rb) / 4, f * qa * f * qb, a, b, (a + b) / 2, a + b, a + b - naive, f * qa * qb, naive / 1000, qa * qb]
    if not _clear(1000 * naive, [1000 * v for v in slips], givens):
        return False

    # checkpoint 3
    w, after = f * qa / a, both / a
    if w.denominator > 60 or after.denominator > 200 or not F(3, 10) <= w <= F(9, 10):
        return False
    if after < F(3, 2) * b:                             # one miss makes the other much more likely
        return False
    # wa_unmoved: f; wa_fog_for_sure: 1, in _clear; wa_hit_rate: qa; wa_joint: f * qa; wa_equal_weathers: qa/(qa + ra); wa_odds;
    # wa_wrong_camera: the fog after a miss of B; the clear air; A's share of all
    other = f * qb / b
    slips = [f, qa, f * qa, qa / (qa + ra), f * qa / (c * ra), other, 1 - w, a, after]
    if not _clear(w, slips, givens):
        return False
    # B's rates mixed with a wrong chance of fog (wa_unmoved, wa_fog_for_sure, wa_hit_rate, wa_joint, wa_equal_weathers), then
    # wa_one_path; wa_joint; wa_same_camera_again; wa_wrong_camera: both/b; the short product; and wa_miss_used_twice: the rates of A
    # once more, after its miss has moved the weather
    mix = lambda v: v * qb + (1 - v) * rb
    slips = [*(mix(v) for v in (f, F(1), qa, f * qa, qa / (qa + ra), F(1, 2), other, 1 - w)), w * qb, both, w * qa + (1 - w) * ra, both / b, naive, a, 1 - after, w * qa * qb + (1 - w) * ra * rb]
    if not _clear(after, slips, givens):
        return False

    # checkpoint 4: the sensor is the worse device on its own, and the better one beside A
    three, thermal = f * qa**3 + c * ra**3, a * s
    if s < F(21, 20) * a or thermal > F(9, 10) * three:
        return False
    # wa_rate_cubed: a**3; wa_plain_mean_of_weathers; for sure in fog: qa**3; wa_two_cameras: squares; wa_shared_out: a/3;
    # wa_weather_counted_twice; wa_first_camera_apart: a * squares; wa_added: 3a; wa_not_per_thousand
    squares = f * qa**2 + c * ra**2
    slips = [a**3, (qa**3 + ra**3) / 2, qa**3, squares, a / 3, a**2, a, thermal, (f * qa)**3 + (c * ra)**3, a * squares, 3 * a, three / 1000]
    if not _clear(1000 * three, [1000 * v for v in slips], givens) or not _far(three, [f * qa**3], NEAR):  # wa_fog_only
        return False
    # wa_fog_only; wa_helps_only_in_fog; wa_plain_mean_of_weathers; wa_added; wa_sensor_alone: s; wa_shared_out: a/2;
    # wa_weather_counted_twice; wa_not_per_thousand; then fog for sure: qa * s, the sensor weighted by the share
    # of fog, and wa_sensor_replaces_camera_in_fog: f * s + c * ra
    slips = [three, f * qa * s, c * ra * s, f * qa * s + c * ra, (qa + ra) / 2 * s, (f * f * qa + c * c * ra) * s, qa * s, a + s, a + s - a * s, s, a, a / 2, (a + s) / 2, a * f * s, both, thermal / 1000, f * s + c * ra]
    return _clear(1000 * thermal, [1000 * v for v in slips], givens)


# The rows below were picked from all the logs and all the rates that fit (887 of 3302 logs, 843 of 97200 sets of
# rates), so that they differ from one another as much as they can. `make` checks each one again.
# (n, a, b, both): A misses more pedestrians than B at indices 0, 1, 4, 5, 8, 9, …, fewer at the others.
LOGS = [
    (400, 50, 32, 12), (500, 60, 50, 18), (600, 42, 100, 22), (800, 64, 150, 36), (400, 80, 70, 44),
    (500, 100, 80, 48), (600, 90, 120, 54), (800, 110, 160, 70), (800, 150, 112, 66), (600, 100, 66, 35),
    (400, 40, 50, 15), (800, 80, 130, 50), (800, 120, 100, 48), (400, 70, 40, 25), (600, 40, 60, 18),
    (800, 100, 136, 52), (600, 120, 110, 70), (800, 150, 128, 80), (500, 75, 80, 51), (800, 130, 160, 80),
    (600, 114, 100, 60), (800, 160, 150, 104), (500, 50, 70, 28), (600, 80, 90, 55), (800, 140, 120, 80),
    (800, 150, 144, 96), (500, 70, 100, 45), (600, 50, 72, 18), (600, 110, 60, 35), (800, 160, 140, 88)]
# (fog, a_fog, a_clear, b_fog, b_clear, heat): in fog A is the worse camera at even indices, B at odd ones.
CROSSINGS = [
    (10, 75, 8, 40, 5, 25), (20, 50, 4, 60, 10, 15), (25, 70, 8, 50, 3, 30), (15, 70, 5, 90, 10, 18), (30, 80, 10, 60, 5, 40),
    (10, 60, 4, 70, 2, 12), (20, 70, 8, 60, 15, 25), (25, 75, 10, 90, 6, 30), (15, 80, 6, 50, 12, 18), (30, 60, 6, 75, 10, 24),
    (10, 60, 4, 50, 15, 18), (20, 50, 5, 70, 3, 15), (25, 80, 8, 30, 4, 40), (15, 70, 10, 80, 4, 20), (30, 80, 10, 70, 8, 35),
    (10, 75, 5, 85, 15, 24), (20, 50, 4, 30, 8, 15), (25, 80, 8, 90, 12, 30), (15, 60, 5, 30, 10, 20), (30, 80, 8, 85, 10, 35),
    (10, 75, 5, 60, 8, 20), (20, 50, 4, 80, 5, 15), (25, 75, 10, 30, 2, 35), (15, 70, 10, 75, 5, 24), (30, 60, 6, 40, 3, 24),
    (10, 75, 6, 90, 4, 15), (20, 50, 5, 40, 6, 15), (25, 75, 10, 80, 15, 35), (15, 70, 5, 40, 10, 30), (30, 60, 6, 85, 10, 25)]


def make(rng, index) -> dict:
    log, rates = LOGS[index], CROSSINGS[index]
    if not _log_fits(*log) or (log[1] > log[2]) != (index // 2 % 2 == 0):
        raise ValueError(f"the log {log} lets a wrong answer of checkpoint 1 pass, or stands at the wrong index")
    if not _rates(*rates) or (rates[1] > rates[3]) != (index % 2 == 0):
        raise ValueError(f"the rates {rates} let a wrong answer pass, or stand at the wrong index")
    return {"log": dict(zip(("n", "a", "b", "both"), log)),
            **dict(zip(("fog", "a_fog", "a_clear", "b_fog", "b_clear", "heat"), rates))}
