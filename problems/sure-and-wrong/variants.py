"""Variants of sure-and-wrong (F-011).

A network says "bird" or "no bird" about a photo by one score z, and p = 1/(1 + e^(-z)) is its
probability of a bird. Five questions; only the photo of 3 comes back, in 4:

1. `p0`, a probability whose score is asked; `k0`, the score then grows by ln k0; `start` and `goal`,
   two probabilities of another photo, and how much its score must grow from one to the other;
2. `k`, the score ln k at which the sigmoid's slope is asked; `s`, a slope that it has at two scores;
3. a photo about which the network is sure and wrong. `truth` "bird": the score is -ln `sure`;
   "none": it is ln `sure`. The slopes of (1 - p)^2 and of -ln p in z (without a bird: of p^2 and of
   -ln(1 - p));
4. the same photo and a second one with the other label, about which the network is right, but not sure:
   its score is ln `mild` with a bird, -ln `mild` without. A weight w multiplies a feature on its way into
   z, `x` for the first photo and `x2` for the second. The slope of each log-loss in w;
5. `photos`, four scores with their labels, and their log-losses. One score is in the hundreds, with
   e^|z| beyond the room of float64; one is between 38 and 80, where 1 + e^(-|z|) is rounded to 1; two
   are ordinary. Two photos have a bird, two have none.

Modes, by the index. `truth` (even: a bird, odd: none) turns every sign of 3 round, and gives the second
photo of 4 the other label: so one of its two photos always has a bird, and there the probability is not
the slope. In 5 the score in the hundreds is always on the wrong side: ln(1 + e^750) is the one loss
that nobody gets, on the form either, without taking the large part out. `mode` says what the middle
score does, by pairs of indices: "one", it is on the right side and costs 0, so only one photo makes a
program that follows the definition print `inf`; "two", it is z > 0 for a photo without a bird and costs
z, and since 1 - 1/(1 + e^(-40)) is 0 there, two photos do. (The first plan let the middle score be the
wrong one and the large one the right one. But the form works out ln(1 + e^40), so such a variant can be
done without the step.)

How the numbers stay exact. Probabilities are fractions with denominators up to 10, so their odds p/(1 -
p) are ratios of small whole numbers, every score of 1 and 2 is the logarithm of such a ratio, and the
slope `s` is p(1 - p) for a fraction p. In 3, p is 1/(sure + 1) or sure/(sure + 1), and in 4 the second
p is 1/(mild + 1) or mild/(mild + 1), so the slopes are fractions. In 5 the ordinary losses are ln(1 +
e^m) with m a multiple of 1/2, typed like that.

A part is drawn again until every wrong answer of its checkpoint misses by more than MARGIN in the
field it gets wrong; the rules are written out below, each with the name of the wrong answer it is there
for. A field is also never a number that somebody would try without thinking (`_lazy`): a number given
on the page, 0, 1, one half, the largest slope 1/4, or an example of how to type an answer (the form's
own, and TYPED, those on the overview), with either sign. The 30 variants are drawn together, in index
order from one seed, so that they share as little as possible. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants stay the same when one is edited or added.
"""

import math
from fractions import Fraction as F

import numpy as np

COUNT = 30
SEED = 20261226
MARGIN, FLOOR = 0.02, 0.002  # a wrong value misses by 2% of the right one, and by 20 times the form's tolerance
TYPED = [7 / 20, math.log(7 / 20), math.exp(-2)]                    # how to type an answer, on the overview
SEEN = [3.2, 2.1, 5.5, 0.96, 0.11, 0.004]                           # the numbers of its figure
FORM = [2 / 3, 1 / 3, 1 / 8, math.sqrt(3) / 2, math.pi / 4]         # and the form's own examples

CHANCES = sorted({F(a, b) for b in range(3, 11) for a in range(1, b)} - {F(1, 2)})
RATIOS = [F(r) for r in ("5/4", "4/3", "5/3", "13/7", "2", "7/3", "5/2", "3", "7/2", "4", "5", "17/3", "6", "7", "8", "9")]
SURE = (14, 17, 19, 29, 31, 39, 49)  # from 14 on the sigmoid is flat: its slope is 1/16 at most
MILD = [F(r) for r in ("3/2", "5/3", "2", "7/3", "5/2", "3", "4")]
FEATURES = (-3.0, -2.5, -2.0, -1.5, 1.5, 2.0, 2.5, 3.0)
ORDINARY = (0.5, 1.0, 1.5, 2.0, 2.5, 3.0)


def _near(x, y) -> bool:
    """Too close to tell a wrong value y from the right one x."""
    return abs(x - y) <= max(MARGIN * abs(x), FLOOR)


def _lazy(x, givens) -> bool:
    """Whether x is a number to try without thinking, up to a little more than the form's tolerance."""
    return any(abs(abs(x) - abs(g)) <= 1e-3 * (1 + abs(g)) for g in [*givens, 0, 1, 0.5, 0.25, *TYPED, *SEEN, *FORM])


def _odds(p):
    return p / (1 - p)


def _sigmoid(z):
    return 1 / (1 + math.exp(-z))


# ---- checkpoint 1: score and probability

def _score(p0, k0):
    """The score of p0 and the probability after it has grown by ln k0, or None when they will not do."""
    a, b = p0.numerator, p0.denominator
    if a * k0 + b - a > 40:
        return None  # the page after draws the odds as cells
    z, p2 = math.log(_odds(p0)), _odds(p0) * k0 / (1 + _odds(p0) * k0)
    # wa_ln_p, wa_sign_of_the_score, wa_no_logarithm, the probability put into the sigmoid
    if any(_near(z, w) for w in (math.log(p0), -z, _odds(p0), _sigmoid(float(p0)))):
        return None
    # wa_probability_times_k, wa_start_forgotten, wa_grows_by_k, and ln k0 added to the probability
    if any(_near(p2, w) for w in (k0 * p0, F(k0, k0 + 1), _sigmoid(z + k0), p0 + math.log(k0), p0)):
        return None
    givens = [p0, 1 - p0, k0, math.log(k0)]
    return None if _lazy(z, givens) or _lazy(p2, givens) else (z, p2)


def _growth(start, goal):
    """How much the score must grow from the probability `start` to `goal`, or None."""
    if start > F(2, 5) or goal < F(3, 5) or start + goal == 1:
        return None  # start + goal = 1: the growth is twice one score, and the figures would be mirrored
    ratio = _odds(goal) / _odds(start)
    if ratio.denominator > 4:
        return None
    # wa_ln_p, wa_change_in_p, wa_no_logarithm, wa_scores_added, and the score of the goal alone
    grow = math.log(ratio)
    added = math.log(_odds(goal) * _odds(start))
    if any(_near(grow, w) for w in (math.log(goal / start), goal - start, ratio, added, math.log(_odds(goal)))):
        return None
    return None if _lazy(grow, [start, goal, goal / start]) else grow


# ---- checkpoint 2: the slope of the sigmoid

def _steep(k, r) -> bool:
    """Whether the slope at ln k, and the slope r/(1 + r)^2 with its scores ln r and -ln r, will do."""
    p, s, z = F(k, k + 1), r / (1 + r) ** 2, math.log(r)
    slope = p * (1 - p)
    if r == k or _near(slope, s):
        return False
    # wa_inner_slope_forgotten, wa_inner_sign_lost, the exponential's slope alone, wa_probability_for_slope,
    # wa_one_over_the_slope, wa_steps_from_zero
    if any(_near(slope, w) for w in (-p * p, -slope, p * p, F(1, k), p, 1 - p, F(k), (p - F(1, 2)) / math.log(k))):
        return False
    # wa_value_not_slope (the score of the probability s), wa_probabilities_not_scores; in either order
    q, value = r / (1 + r), math.log(_odds(s))
    if _near(z, abs(value)) or _near(z, q) or _near(z, 1 - q):
        return False
    return not (_lazy(slope, [k, math.log(k), F(1, k), s]) or _lazy(z, [s, 1 - s, k, math.log(k)]))


# ---- checkpoint 3: sure and wrong

def _pull(sure) -> bool:
    """Whether the two slopes in the score will do. The photo with a bird; without one every sign turns round."""
    p = F(1, sure + 1)
    square, log = -2 * p * (1 - p) ** 2, -(1 - p)
    # wa_no_chain_rule, wa_sign_of_the_error, wa_two_forgotten, wa_other_label
    if any(_near(square, w) for w in (-2 * (1 - p), -square, square / 2, -p * (1 - p), 2 * p * p * (1 - p))):
        return False
    # wa_one_over_p, wa_logarithm_ignored, wa_other_label (and so target minus prediction), and
    # wa_probability_as_slope, which is close in the square when the network is very sure, but not here
    if any(_near(log, w) for w in (-1 / p, -p * (1 - p), p, -p, -log, F(-1))):
        return False
    # without a bird the log-loss's slope is the probability itself; the square's must catch who types that
    if _near(-square, 1 - p):
        return False
    givens = [sure, math.log(sure), p, F(1, sure)]
    return not any(_lazy(v, givens) for v in (square, log))


# ---- checkpoint 4: one weight

def _weight(odds, bird, x) -> bool:
    """Whether the slope of the log-loss in the weight will do, for a photo whose p has these odds."""
    p, x = odds / (1 + odds), F(x)
    pull = p - 1 if bird else p
    in_p = -1 / p if bird else 1 / (1 - p)
    flat = p * (1 - p) * (-1 if bird else 1)
    # wa_feature_forgotten, wa_slope_in_the_feature, wa_one_over_p, wa_logarithm_ignored, wa_other_label,
    # wa_sign_of_the_error, and p taken for the slope of the sigmoid
    wrong = (pull, pull / x, in_p * x, flat * x, (p if bird else p - 1) * x, -pull * x, in_p * p * x)
    if any(_near(pull * x, w) for w in wrong):
        return False
    # wa_target_forgotten: the two photos have different labels, so it misses at the one with a bird
    if bird and _near(pull * x, p * x):
        return False
    return not _lazy(pull * x, [x, p, 1 - p, odds, 1 / odds, math.log(odds)])


def _pair(sure, x, mild, x2, bird) -> bool:
    """Whether the two photos will do together; `bird` is the label of the first one."""
    first, second = (F(1, sure), 1 / mild) if bird else (F(sure), mild)  # the odds: wrong and sure, right and unsure
    if abs(x) == abs(x2) or not (_weight(first, bird, x) and _weight(second, not bird, x2)):
        return False
    slope = lambda odds, y, v: (odds / (1 + odds) - y) * F(v)
    one, two = slope(first, bird, x), slope(second, not bird, x2)
    # the two answers are told apart, and the second is not had with the feature of the first
    return not (_near(one, two) or _near(one, -two) or _near(two, slope(second, not bird, x)))


# ---- checkpoint 5: scores that break the program

def _loss(m):
    """ln(1 + e^m) for the distance m on the wrong side."""
    return max(m, 0) + math.log1p(math.exp(-abs(m)))


def _batch(photos) -> bool:
    """Whether four (score, bird) will do: each wrong way misses by far at one photo or more."""
    ms = [-z if bird else z for z, bird in photos]
    right = [_loss(m) for m in ms]
    ways = [
        [min(v, -math.log(1e-7)) for v in right],                    # wa_clipped
        [_loss(-m) for m in ms],                                     # wa_labels_swapped
        [_loss(-z) for z, _ in photos],                              # wa_labels_ignored
        [max(m, 0) for m in ms],                                     # wa_large_part_only
        [m for m in ms],                                             # wa_logarithm_of_a_sum
        [_loss(abs(m)) for m in ms],                                 # wa_always_wrong
        [abs(m) for m in ms],
        [_loss(max(-500, min(500, m))) for m in ms],                 # wa_score_clipped
    ]
    if any(all(_near(a, b) for a, b in zip(right, way)) for way in ways):
        return False
    return not any(_lazy(v, [z for z, _ in photos]) for v, (z, _) in zip(right, photos) if abs(z) < 10)


# ---- the 30 variants

def _all() -> list[dict]:
    rng = np.random.default_rng(SEED)
    pick = lambda things: things[int(rng.integers(len(things)))]
    shuffled = lambda things: [things[int(i)] for i in rng.permutation(len(things))]
    used: dict = {}

    def fresh(kind, things, key=lambda t: t):
        """One of the things whose key has come up least so far."""
        count = lambda t: used.get((kind, key(t)), 0)
        least = min(map(count, things))
        chosen = pick([t for t in things if count(t) == least])
        used[(kind, key(chosen))] = least + 1
        return chosen

    scores = [(p, k) for p in CHANCES for k in range(2, 10) if _score(p, k)]
    growths = [(a, b) for a in CHANCES for b in CHANCES if a < b and _growth(a, b)]
    steeps = [(k, r) for k in range(2, 20) for r in RATIOS if _steep(k, r)]
    pulls = [n for n in SURE if _pull(n)]
    out = []
    for index in range(COUNT):
        truth = "bird" if index % 2 == 0 else "none"
        mode = "one" if index // 2 % 2 == 0 else "two"
        low = index % 4 in (0, 3)
        p0, k0 = fresh("p0", [c for c in scores if (c[0] < F(1, 2)) == low], key=lambda c: c[0])
        start, goal = fresh("ratio", [g for g in growths if p0 not in g and _odds(g[1]) / _odds(g[0]) not in (k0, _odds(p0))],
                            key=lambda g: _odds(g[1]) / _odds(g[0]))
        r = fresh("s", [r for r in RATIOS if r != _odds(p0) and r != 1 / _odds(p0)])
        k = fresh("k", [k for k, t in steeps if t == r and k != k0])
        sure = fresh("sure " + truth, [n for n in pulls if n != k])
        mild = fresh("mild", [m for m in MILD if m not in (r, k0) and any(
            _pair(sure, a, m, b, truth == "bird") for a in FEATURES for b in FEATURES)])
        x, x2 = fresh("signs", [(a, b) for a in FEATURES for b in FEATURES if _pair(sure, a, mild, b, truth == "bird")],
                      key=lambda c: (c[0] > 0, c[1] > 0))
        bigs = [n for n in range(720, 1000, 5) if ("big", n) not in used]
        middles = [n for n in range(38, 81) if ("middle", n) not in used]
        for _ in range(1000):
            big, middle = pick(bigs), pick(middles)
            one, two = shuffled(ORDINARY)[:2]
            bird = index % 8 < 4                    # the large score is wrong: low for a bird, or high for none
            photos = [(-big, True)] if bird else [(big, False)]
            if mode == "one":
                photos.append((-middle, False) if bird else (middle, True))
            else:
                photos.append((middle, False))
            labels = [True, True] if mode == "two" and not bird else shuffled([True, False])
            # of the two ordinary scores one is on the right side, one on the wrong
            photos += [(one if labels[0] else -one, labels[0]), (-two if labels[1] else two, labels[1])]
            photos = shuffled(photos)
            if _batch(photos):
                break
        else:
            raise RuntimeError(f"no batch for variant {index}")
        used[("big", big)] = used[("middle", middle)] = 1
        out.append({"truth": truth, "mode": mode,
                    "p0": [p0.numerator, p0.denominator], "k0": k0,
                    "start": [start.numerator, start.denominator], "goal": [goal.numerator, goal.denominator],
                    "k": k, "s": [(r / (1 + r) ** 2).numerator, (r / (1 + r) ** 2).denominator],
                    "sure": sure, "x": x, "mild": [mild.numerator, mild.denominator], "x2": x2,
                    "photos": [{"z": z, "bird": bird} for z, bird in photos]})
    return out


_DRAWN: list[dict] = []


def make(rng, index) -> dict:
    if not _DRAWN:
        _DRAWN.extend(_all())
    return _DRAWN[index]
