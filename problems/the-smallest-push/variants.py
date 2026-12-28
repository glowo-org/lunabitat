"""Variants of the-smallest-push (F-011).

One photo per variant, 32 by 32 pixels, and the score that a network gives it. Four questions about what the
greys of its pixels do to the score:

1. all pixels but two are frozen. The two have the greys `a` and `b`, and the score is
   z = p a^2 + q a b + r b^2 + c, which is `z0` at these greys; `k` holds p, q, r and c. The learner gives its two slopes;
2. a gets lighter by `da`: how far b must change so that, by the slopes, the score stays;
3. the push (da, db) of length `L` that, by the slopes, moves the score most towards 0 and beyond;
4. the whole photo: `groups` says how many pixels have which slope, [slope, count], the two of 1 among them; all
   other pixels have the slope 0. Every pixel may change by at most `limit`: the smallest one that brings the score to 0.

What varies, besides the numbers. By the index: the photo (even: "stop", a stop sign with a score above 0, which has
to fall; odd: "entry", a no-entry sign with a score below 0, which has to rise), the signs of the two slopes (all
four pairs in turn) and their sizes (five pairs, so that the gradient has a whole length: 3 and 4, 5 and 12, ...).
Either pixel may be the one that matters more.

Everything is exact. The greys are tenths, the slopes and the score whole numbers. The answer of 2 has at most four
digits after the point, those of 3 are L times a fraction, and that of 4 is a fraction with a small denominator.

A part is redrawn until every wrong answer of its checkpoint misses by far more than the form's tolerance (of 4,
which has a finer one, 0.00001, two wrong answers come nearer: see `_photo`); the rules are written out below, each
with the name of the wrong answer it is there for. A box is also never a number that somebody would try without
thinking (`_lazy`): a number given on the page, 0, 1, one half, a step of 1/255, or an example of how to type an
answer, with either sign. No box of 3 is a number that the pages of 2 show (`_told`). All pushes leave the greys
between 0 and 1, and are small enough for the slopes to be a fair guide (`_fair`). The 30 variants are drawn
together, in index order from one seed, so that no two share a formula, or an answer of 2, 3 or 4 with the same
slopes. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants stay the same when one is edited or added.
"""

import math
from fractions import Fraction as F

import numpy as np

COUNT = 30
SEED = 20261228
PIXELS = 32 * 32
LEGS = ((3, 4), (5, 12), (6, 8), (8, 15), (9, 12))
SIGNS = ((1, -1), (-1, -1), (-1, 1), (1, 1))
TENTHS = [F(n, 10) for n in range(2, 9)]
COUNTS = [(m, n) for m in (10, 20, 30, 40) for n in (30, 40, 50, 60, 70, 80) if n > m]  # few pixels matter much
CAP = 20  # the largest number in front of a term
TYPED = [F(7, 3), F(2, 7) - F(1, 10)]  # the overview's examples: a fraction and a calculation
FORM = [F(2, 3), F(1, 3), F(1, 8), F(math.sqrt(3) / 2), F(math.pi / 4)]  # and the form's
SHOWN = [F(1, 50), F(8), F(1)]  # the numbers of the overview's figure: the limit and the two scores


def _lazy(x, givens) -> bool:
    """Whether x is a number to try without thinking, with either sign (up to the form's tolerance)."""
    return any(abs(abs(x) - abs(g)) <= F(3, 10000) for g in [*givens, 0, 1, F(1, 2), *TYPED, *FORM])


def _apart(right, wrong, gap) -> bool:
    """Whether some box of a wrong answer misses by more than `gap`."""
    return any(abs(x - y) > gap for x, y in zip(right, wrong))


def _fair(f, da, db, effect) -> bool:
    """Whether the slopes are a fair guide for this change: the true score misses by less than a seventh of `effect`."""
    return 7 * abs(f["p"] * da * da + f["q"] * da * db + f["r"] * db * db) < abs(effect)


# ---- checkpoint 1: the formula and its two slopes

def _formulas(legs, signs) -> list[dict]:
    out = []
    for a in TENTHS:
        for b in TENTHS:
            for x, y in (legs, legs[::-1]):
                ga, gb = signs[0] * x, signs[1] * y
                for q in range(-CAP, CAP + 1):
                    p, r = (ga - q * b) / (2 * a), (gb - q * a) / (2 * b)
                    if a == b or q == 0 or any(v.denominator != 1 or v == 0 or abs(v) > CAP for v in (p, r)):
                        continue
                    value = p * a * a + q * a * b + r * b * b
                    if (10 * value).denominator == 1 and _slopes(a, b, p, q, r, ga, gb):
                        out.append({"a": a, "b": b, "p": p, "q": q, "r": r, "ga": ga, "gb": gb, "value": value})
    return out


def _slopes(a, b, p, q, r, ga, gb) -> bool:
    right = (F(ga), F(gb))
    wrong = [
        (2 * p * a, 2 * r * b),                          # wa_other_pixel_is_zero (the mixed term is lost)
        (2 * p * a + q, 2 * r * b + q),                  # wa_mixed_term_without_its_pixel
        (2 * p * a + q * (a + b), 2 * r * b + q * (a + b)),  # wa_both_move
        (gb, ga),                                        # wa_exchanged
        (p * a + q * b, r * b + q * a),                  # wa_power_without_its_two
        (2 * p + q * b, 2 * r + q * a),                  # wa_two_without_its_pixel
        (ga + r * b * b, gb + p * a * a),                # wa_frozen_term_stays
        (F(ga + gb), F(ga + gb)),                        # wa_one_slope_for_both
        (2 * p * a - q * b, 2 * r * b - q * a),          # wa_sign_of_the_mixed_term
    ]
    if not all(_apart(right, w, F(1, 10)) for w in wrong):
        return False
    return not any(_lazy(F(g), [a, b, p, q, r, 2 * p, 2 * r]) for g in (ga, gb))


# ---- checkpoint 2: the change that keeps the score

def _keeps(f) -> list[tuple]:
    a, b, p, q, r, ga, gb = (f[k] for k in ("a", "b", "p", "q", "r", "ga", "gb"))
    out = []
    for da in (F(n, 100) for n in (3, 4, 5, 6, 8)):
        db = -F(ga, gb) * da
        if (10000 * db).denominator != 1 or not F(1, 50) <= abs(db) <= F(3, 25) or not 0 < b + db < 1:
            continue
        # wa_exact_score: the root of the true formula that is nearest to the answer
        lin, const = gb + q * da, ga * da + p * da * da
        root = float(lin * lin - 4 * r * const)
        if root < 0:
            continue
        exact = min(((-float(lin) + s * math.sqrt(root)) / float(2 * r) for s in (1, -1)), key=lambda x: abs(x - float(db)))
        slope_after = gb + q * da
        near = [F(exact)] + ([-ga * da / slope_after] if slope_after else [])  # ..., wa_slope_after_a_has_moved
        far = [
            -F(gb, ga) * da,                 # wa_upside_down
            -da, da,                         # wa_same_size, wa_moves_along
            -db,                             # wa_sign
            -ga * da,                        # wa_stops_at_the_score
            -ga * gb * da,                   # wa_multiplies
            -F(ga, gb),                      # wa_forgets_the_step
            b + db,                          # wa_new_grey
        ]
        if any(abs(db - w) < F(1, 2000) for w in near) or any(abs(db - w) < F(1, 200) for w in far):
            continue
        if _fair(f, da, db, ga * da) and not _lazy(db, [a, b, da, a + da, F(1, 100)]):
            out.append((da, db))
    return out


# ---- checkpoint 3: the best push of one length

def _pushes(f, way) -> list[tuple]:
    """The lengths that will do; `way` is -1 when the score has to fall."""
    a, b, ga, gb = f["a"], f["b"], f["ga"], f["gb"]
    size, out = F(math.isqrt(ga * ga + gb * gb)), []
    sg = lambda x: 1 if x > 0 else -1
    for L in (F(1, 10), F(3, 20), F(1, 5)):
        push = (way * L * ga / size, way * L * gb / size)
        if not _fair(f, *push, L * size) or not all(F(1, 50) <= g + d <= F(49, 50) for g, d in zip((a, b), push)):
            continue
        steep_a = abs(ga) > abs(gb)
        wrong = [
            (way * L * sg(ga), F(0)) if steep_a else (F(0), way * L * sg(gb)),       # wa_all_in_one_pixel
            tuple(way * F(float(L) / math.sqrt(2)) * sg(g) for g in (ga, gb)),       # wa_same_for_both
            tuple(way * L * g / (abs(ga) + abs(gb)) for g in (ga, gb)),              # wa_shares_add_to_the_length
            (-push[0], -push[1]),                                                    # wa_the_other_way
            (way * L * sg(ga) * abs(gb) / size, way * L * sg(gb) * abs(ga) / size),  # wa_more_for_the_flatter_one
            (-L * gb / size, L * ga / size), (L * gb / size, -L * ga / size),        # wa_along_the_level_line
            (way * L * ga, way * L * gb),                                            # wa_length_not_set
            (way * F(ga) / size, way * F(gb) / size),                                # wa_length_one
            (a + push[0], b + push[1]),                                              # wa_new_greys
            (push[0], -push[1]), (-push[0], push[1]),                                # wa_one_sign_lost
        ]
        if all(_apart(push, w, F(1, 200)) for w in wrong) and not any(_lazy(x, [a, b, L, L / 2, F(1, 100)]) for x in push):
            out.append((L, push))
    return out


def _told(keep, push) -> bool:
    """Whether the pages of checkpoint 2, which show `da` and the change of b, show a box of this push too, rounded or not."""
    return any(round(abs(x), digits) == abs(shown) for x in push[1] for shown in keep for digits in (2, 3, 4))


# ---- checkpoint 4: the whole photo

def _photo(f, way, z, gc, many, few) -> dict | None:
    """The score `z` away from 0, and the groups of slopes: None when they will not do for this pair of slopes."""
    ga, gb = f["ga"], f["gb"]
    size, c = math.hypot(ga, gb), -way * z - f["value"]
    if z in (8, abs(ga), abs(gb)) or abs(c) > 25 or abs(c) in (abs(ga), abs(gb)):
        return None
    # wa_constant_stays, wa_score_over_grey
    if abs(c) < 1 or not _apart((ga, gb), (-way * z / f["a"], -way * z / f["b"]), F(1, 10)):
        return None
    if z / size * max(abs(ga), abs(gb)) / size < 0.6:
        return None  # with two pixels alone, the larger change would have to be a large one
    if abs(gc) in (abs(ga), abs(gb)) or len({ga > 0, gb > 0, gc > 0}) == 1:
        return None  # with one sign for all, wa_signs_cancel would be right
    if abs(ga) < abs(gb):
        few = few[::-1]
    groups = [[ga, few[0]], [gb, few[1]], [gc, many]]
    pull = [abs(s) * n for s, n in groups]
    e, signed = F(z, sum(pull)), sum(s * n for s, n in groups)
    up = sum(s * n for s, n in groups if s > 0)
    if e.denominator > 200 or not F(1, 200) <= e < F(1, 50) or signed == 0:
        return None
    wrong = [
        F(z, abs(signed)),                                     # wa_signs_cancel
        F(z / math.sqrt(sum(s * s * n for s, n in groups))),   # wa_length_of_the_gradient
        F(z, up), F(z, sum(pull) - up),                        # wa_one_direction_only
        F(z, sum(abs(s) for s, _ in groups)),                  # wa_counts_forgotten
        F(z, sum(n for _, n in groups)), F(z, PIXELS),         # wa_slopes_forgotten, wa_shared_by_all_pixels
        F(z, max(pull)),                                       # wa_strongest_group_only
        F(z, abs(ga) + abs(gb)), F(z / size),                  # wa_the_two_pixels_only, the length of their push
        e / 2, 2 * e,                                          # wa_from_end_to_end, its counterpart
    ]
    if any(abs(e - w) < F(3, 2000) for w in wrong):
        return None
    # wa_own_two_added_again, wa_own_two_taken_out: near, so this step has a tolerance of its own, 0.00001
    own = abs(ga) + abs(gb)
    if any(abs(e - w) < F(1, 20000) for w in (F(z, sum(pull) + own), F(z, sum(pull) - own))):
        return None
    if _lazy(e, [F(1, 255), F(2, 255), F(1, 100), F(1, PIXELS), *SHOWN]):
        return None
    return {"z0": -way * z, "c": c, "groups": groups, "e": e}


PHOTOS = [(z, gc, many, few) for z in range(6, 25) for gc in (1, -1, 2, -2) for many in range(150, 401, 50) for few in COUNTS]


# ---- the 30 variants

def _all() -> list[dict]:
    rng = np.random.default_rng(SEED)
    pick = lambda things: things[int(rng.integers(len(things)))]
    mixed = lambda things: (things[int(i)] for i in rng.permutation(len(things)))
    known: dict = {}  # the formulas of each pair of slopes
    out, seen, greys = [], set(), []
    for index in range(COUNT):
        way = -1 if index % 2 == 0 else 1
        kind = LEGS[index % len(LEGS)], SIGNS[(index // 2) % len(SIGNS)]
        formulas = known.setdefault(kind, _formulas(*kind))
        # first the greys that no variant has yet
        order = sorted(mixed(formulas), key=lambda f: greys.count((f["a"], f["b"])))
        for f in order:
            slopes = f["ga"], f["gb"]
            keeps = [k for k in _keeps(f) if ("keep", slopes, k[0]) not in seen]
            pushes = [k for k in _pushes(f, way) if ("push", way, slopes, k[0]) not in seen]
            if ("f", f["p"], f["q"], f["r"]) in seen or not (keeps and pushes):
                continue
            photo = next((g for g in (_photo(f, way, *k) for k in mixed(PHOTOS)) if g and ("e", g["e"]) not in seen), None)
            if photo:
                break
        else:
            raise ValueError(f"no variant left for index {index}")
        keep, push = pick(keeps), pick(pushes)
        if _told(keep, push):  # another length, or else another step, without a new draw: the other variants stay
            others = [(keep, other) for other in pushes] + [(other, push) for other in keeps]
            keep, push = next(pair for pair in others if not _told(*pair))
        seen |= {("f", f["p"], f["q"], f["r"]), ("keep", slopes, keep[0]),
                 ("push", way, slopes, push[0]), ("e", photo["e"])}
        greys.append((f["a"], f["b"]))
        out.append({"mode": "stop" if way < 0 else "entry", "a": float(f["a"]), "b": float(f["b"]),
                    "k": [int(f["p"]), int(f["q"]), int(f["r"]), float(photo["c"])], "z0": int(photo["z0"]),
                    "da": float(keep[0]), "L": float(push[0]), "groups": photo["groups"]})
    return out


_DRAWN: list[dict] = []


def make(rng, index) -> dict:
    if not _DRAWN:
        _DRAWN.extend(_all())
    return _DRAWN[index]
