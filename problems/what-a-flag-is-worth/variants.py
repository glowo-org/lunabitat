"""Variants of what-a-flag-is-worth (F-011).

What varies. Checkpoints 1 to 3: how rare the generated pictures are on the first site (1, 2, 4 or 5 in 100, by
index), how many of them the filter flags, how many real photos it flags by mistake, how common generated pictures
are on the second site, and how often a flag is to be right in checkpoint 3. Checkpoint 4: the shares of the three
animals and the nine percentages of the label table; on even indices foxes and dogs are mixed up most, on odd ones
foxes and cats.

Everything is a whole percent, so in 10,000 uploads every group is a whole number of pictures, and every answer is a
fraction. The filter of checkpoint 3 may make a whole number of mistakes in 10,000 uploads.

Each part is drawn again until no wrong method and no lazy guess comes near a reference value; the rules are written
out below, each naming the wrong answer it is there for. This file reads no other file of the problem, so the variants
stay the same when a reference or a wrong answer is edited or added.
"""
from fractions import Fraction as F

COUNT = 30
MARGIN = F(1, 100)   # a wrong value must miss by this share of the value, 100 times the form's tolerance
NEAR = F(1, 500)     # a slip that changes little by its nature, and a number copied from a page, by this one
TYPED = 1250          # how to type a large number, on the overview
EXAMPLES = [F(87, 100), F(13, 100), F(77, 100), F(23, 100), F(7, 100), F(3, 8)]  # numbers on the overview: no answer is one of them


def _pick(rng, items):
    return items[int(rng.integers(len(items)))]


def _far(value: F, others, margin=MARGIN) -> bool:
    return all(abs(value - o) > margin * abs(value) for o in others)


def _clear(value: F, wrong, givens, scale=1) -> bool:
    """`value` is away from the wrong values, and from what somebody types without working: 0, 1, a half, a given
    percent or what is missing from it to 100, all of them times `scale` (1000 where a page asks "in 1,000")."""
    lazy = [F(0), F(1), F(1, 2)] + EXAMPLES + [F(g, 100) for g in givens] + [1 - F(g, 100) for g in givens]
    return _far(value, wrong) and _far(value, [scale * v for v in lazy] + [100 * v for v in lazy], NEAR)


def _filter(rng, rare: int) -> dict | None:
    """Checkpoints 1 to 3, in percent."""
    hit, false = _pick(rng, (70, 72, 75, 78, 80, 84, 85, 90, 92, 95)), _pick(rng, (2, 3, 4, 5, 6, 8, 10))
    common, want = _pick(rng, (20, 25, 30, 35, 40)), _pick(rng, (60, 75, 80))
    # no two givens alike: a number on the tree must say where it comes from
    if len({rare, hit, 100 - hit, false, common, want}) < 6:
        return None
    r, h, a, s, w = (F(v, 100) for v in (rare, hit, false, common, want))
    givens = (rare, hit, false, common, want)

    # checkpoint 1
    true, wrong = r * h, (1 - r) * a
    flags, worth = true + wrong, true / (true + wrong)
    # below a half, so that most flags are wrong; not so small that the picture of the flagged ones cannot be read
    if not F(12, 100) <= worth <= F(45, 100) or worth.denominator > 160:
        return None
    # wa_hit_rate: h; wa_only_right_flags: 1, in _clear; wa_equal_shares: h/(h + a); wa_odds: true/wrong; wa_joint: true;
    # wa_one_minus_false: 1 - a; wa_share_of_wrong_flags: 1 - worth; and r, as if the flag said nothing
    if not _clear(worth, [h, h / (h + a), true / wrong, true, 1 - a, 1 - worth, r, flags], givens):
        return None
    # `flags`: only the right ones (wa_only_right_flags), only the wrong ones, half of the uploads generated
    # (wa_equal_shares), and one rate for all uploads. wa_false_rate_on_all counts r * a more, two pictures or more
    if not _far(10000 * flags, [10000 * true, 10000 * wrong, 10000 * (h + a), 5000 * (h + a), 10000 * h, 10000 * a, 10000 * r]):
        return None

    if 10000 * flags == TYPED:
        return None

    # checkpoint 2
    worth2 = s * h / (s * h + (1 - s) * a)
    missed, passed = s * (1 - h), (1 - s) * (1 - a)
    quiet = missed / (missed + passed)
    if worth2.denominator > 160 or quiet.denominator > 250 or not F(60, 100) <= worth2 <= F(95, 100):
        return None
    before = r * (1 - h) / (r * (1 - h) + (1 - r) * (1 - a))
    # wa_hit_rate, wa_same_worth, wa_equal_shares, wa_joint, wa_odds; then 1 - a, the wrong flags, and s alone
    if not _clear(worth2, [h, worth, h / (h + a), s * h, s * h / ((1 - s) * a), 1 - a, 1 - worth2, s], givens):
        return None
    # wa_hit_rate and wa_quiet_misses: 1 - h; wa_same_worth: the first site; wa_joint: the product alone;
    # wa_equal_shares; wa_odds; the real photos without a flag; wa_quiet_left_over: 1 - worth2; all without a flag; s
    slips = [1 - h, before, missed, (1 - h) / (1 - h + 1 - a), missed / passed, 1 - quiet, 1 - worth2, missed + passed, s]
    if not _clear(1000 * quiet, [1000 * v for v in slips], givens, 1000):
        return None

    # checkpoint 3
    may = true * (1 - w) / w                            # false flags, as a share of all uploads
    if (10000 * may).denominator != 1:
        return None
    need = may / (1 - r)
    slips = [
        1 - w,                                          # wa_share_of_the_flags
        true * (1 - w) / (1 - r),                       # wa_share_of_the_true_flags
        h * (1 - w) / w,                                # wa_equal_shares
        r * (1 - w) / w / (1 - r),                      # wa_every_one_found
        flags * (1 - w) / (1 - r),                      # wa_share_of_the_old_flags
        10 * may,                                       # wa_not_per_thousand: the count in 10,000 uploads
        true * w / (1 - w) / (1 - r),                   # wa_upside_down
        true * w / (1 - r), true / (1 - r),             # stopped on the way
        a - need, a * (1 - w), a * worth / w, a,        # wa_scaled_down: the old rate cut in the ratio of the two worths
    ]
    if not _clear(1000 * need, [1000 * v for v in slips], givens, 1000):
        return None
    if not _far(1000 * need, [1000 * may], NEAR):       # wa_of_all_uploads: divided by all uploads, not by the real ones
        return None
    return {"rare": rare, "hit": hit, "mistaken": false, "common": common, "want": want}


def _labels(rng, mixed: str) -> dict | None:
    """Checkpoint 4: the shares of cats, dogs and foxes, and for each animal how often it gets each label, in percent."""
    fox = _pick(rng, (4, 5, 6, 8, 10))
    cat = _pick(rng, tuple(range(40, 71, 5)))
    dog = 100 - fox - cat
    if dog < 20 or abs(cat - dog) < 5:
        return None
    small, large = (1, 2, 3), (3, 4, 5, 6)
    cat_fox, dog_fox = (_pick(rng, small), _pick(rng, large)) if mixed == "dog" else (_pick(rng, large), _pick(rng, small))
    fox_cat, fox_dog = (_pick(rng, (4, 5, 6)), _pick(rng, (10, 12, 14, 15))) if mixed == "dog" else (_pick(rng, (10, 12, 14, 15)), _pick(rng, (4, 5, 6)))
    cat_dog, dog_cat = _pick(rng, (2, 3, 4, 5, 6)), _pick(rng, (2, 3, 4, 5, 6))
    if cat_fox == dog_fox:
        return None
    table = [[100 - cat_dog - cat_fox, cat_dog, cat_fox], [dog_cat, 100 - dog_cat - dog_fox, dog_fox], [fox_cat, fox_dog, 100 - fox_cat - fox_dog]]
    shares = [cat, dog, fox]
    c, d, f = (F(v, 100) for v in shares)
    right = [F(table[k][k], 100) for k in range(3)]
    cf, df, ff = (F(row[2], 100) for row in table)
    givens = [*shares, *(v for row in table for v in row)]

    true = f * ff
    row = sum(F(s * v, 10000) for s, v in zip(shares, table[2]))                                # wa_row_for_column
    columns = sum(F(shares[k] * table[j][k], 10000) for k in range(3) for j in range(3) if j != k)  # wa_row_for_column
    labelled = c * cf + d * df + true
    trust = true / labelled
    errors = [1 - r for r in right]
    mislabelled = c * errors[0] + d * errors[1] + f * errors[2]
    if trust.denominator > 250 or not F(35, 100) <= trust <= F(75, 100):
        return None
    # the page after says that fox labels are wrong far more often than labels are on the whole
    if 1 - trust < 3 * mislabelled or labelled < f:
        return None
    # wa_share_of_foxes: f; wa_joint: true; wa_equal_shares: the mean of the column; wa_cats_forgotten, wa_dogs_forgotten;
    # wa_row_for_column
    if not _clear(labelled, [f, true, (cf + df + ff) / 3, cf + df + ff, labelled - true, c * cf + true, d * df + true, mislabelled, row], givens):
        return None
    # wa_hit_rate: ff; wa_equal_shares: ff over the sum of the column; wa_joint; wa_odds; wa_cats_forgotten, wa_dogs_forgotten;
    # wa_row_for_column
    slips = [ff, ff / (cf + df + ff), true, true / (labelled - true), true / (c * cf + true), true / (d * df + true),
             1 - trust, f, f / labelled, true / f, 1 - mislabelled, true / row]
    if not _clear(trust, slips, givens):
        return None
    # wa_mean_of_error_rates and wa_equal_shares; wa_wrong_fox_labels: 1 - trust; wa_only_fox_labels; the right labels;
    # wa_row_for_column
    slips = [sum(errors) / 3, 1 - trust, labelled - true, 1 - mislabelled, sum(errors), f * errors[2], labelled,
             c * errors[0] + d * errors[1], columns, *errors]
    if not _clear(mislabelled, slips, givens):
        return None
    return {"shares": shares, "table": table, "mixed": mixed}


def make(rng, index) -> dict:
    rare = (1, 2, 4, 5)[index % 4]
    mixed = ("dog", "cat")[index % 2]
    # drawn one after the other, so each part keeps its own numbers when the other is drawn again
    first = next(d for d in iter(lambda: _filter(rng, rare), 0) if d)
    second = next(d for d in iter(lambda: _labels(rng, mixed), 0) if d)
    return {**first, "photos": second}
