"""Variants of what-the-mask-leaves (F-011).

One program per variant: it hides words in texts of `words` words, each by itself with the chance `chance` (in
hundredths) in checkpoints 1 and 2. In checkpoint 3 it has two kinds of masks: the one it had so far, and another one
with the chance `other`. `light_share` (in hundredths) of all texts get the mask with the smaller chance.

By index the chance is above and below 1/2 in turn, so the mask of checkpoints 1 and 2 is the heavy one of checkpoint 3
in every second variant. All answers are exact decimals of at most 8 digits.

A variant is drawn again until no wrong method and no lazy guess comes near an answer. The rules are written out below,
each naming the wrong answer it is there for. This file reads no other file of the problem, so the variants stay the
same when a reference or a wrong answer is edited or added.
"""
from fractions import Fraction as F

COUNT = 30
NEAR = F(1, 100)  # a wrong answer must miss by this part of the answer, about 50 times what the form allows

LENGTHS = (8, 10, 11, 14, 15, 16)  # not 9 and 12: the texts that the pages draw have as many words
HEAVY = (70, 60, 80, 65, 75, 55)   # not 1/2, where hidden and seen words are equally many
LIGHT = (30, 40, 35, 45)           # below 0.3 hardly any word is without a clue, and there is nothing to draw
OTHER_LIGHT, OTHER_HEAVY = (20, 30, 40), (60, 70, 80, 90)
SHARES = (20, 25, 30, 40, 60, 70, 75, 80)


def _clear(value: F, wrong) -> bool:
    """No wrong value comes near, and rounding to a whole number or to one half is wrong too."""
    return all(abs(value - w) >= NEAR * value for w in wrong) and abs(2 * value - round(2 * value)) >= F(1, 25)


def _no_clue(n: int, c: F) -> F | None:
    """Checkpoint 1: hidden words that have no seen word beside them."""
    q, m, k = 1 - c, n - 2, n * c
    v = 2 * c**2 + m * c**3
    wrong = [
        n * c**3,                                    # wa_ends_like_the_rest
        m * c**3,                                    # wa_ends_left_out
        c**2 + (n - 1) * c**3,                       # wa_one_end
        2 * c + m * c**3,                            # wa_ends_always_without
        2 * c + m * c**2,                            # wa_word_itself_forgotten
        c + (n - 1) * c**2,                          # wa_one_side_only
        (n - 1) * c**2, n * c**2,                    # wa_pairs
        2 * c**2 + m * c * (1 - q**2),               # wa_one_hidden_neighbour_is_enough
        2 * c * q + m * c * q**2,                    # wa_hidden_by_itself
        2 * q * c + m * q * c**2,                    # wa_seen_between_hidden
        m * c * q**2, n * c * q**2, m * q * c**2, n * q * c**2,  # the last two with all words alike
        2 * q**2 + m * q**3,                         # wa_hidden_and_seen_swapped
        k, n * q,                                    # wa_hidden_words
        v / n,                                       # wa_chance_of_one_word
        v / k,                                       # wa_share_of_the_hidden
        1 - (1 - c**2) ** 2 * (1 - c**3) ** m,       # wa_at_least_one
        4 * c + 3 * m * c,                           # wa_chances_added
        (2 * k * (k - 1) + k * (k - 1) * (k - 2)) / (n * (n - 1)),  # wa_always_as_many_hidden
        c**n, c**3, c**2, c**2 + c**3,
    ]
    return v if _clear(v, wrong + _givens(n, c)) else None


def _gaps(n: int, c: F) -> F:
    return c + (n - 1) * c * (1 - c)


def _gaps_apart(n: int, c: F, before: F) -> F | None:
    """Checkpoint 2: gaps, that is, runs of hidden words."""
    q, m, k, v = 1 - c, n - 2, n * c, _gaps(n, c)
    wrong = [
        (n - 1) * c * q,                             # wa_first_word_forgotten
        n * c * q,                                   # wa_first_word_like_the_rest
        c + n * c * q,                               # wa_one_word_too_many
        2 * c + m * c * q,                           # wa_last_word_like_the_first
        2 * v, 2 * (n - 1) * c * q,                  # wa_both_ends_of_a_gap, wa_borders
        k, n * q,                                    # wa_words_not_gaps
        q + (n - 1) * c * q,                         # wa_pieces_of_seen_words
        1 + 2 * (n - 1) * c * q,                     # wa_all_pieces
        c**2 + m * q * c**2,                         # wa_two_words_or_more
        2 * c * q + m * c * q**2,                    # wa_single_words_only
        (n - 1) * c * q - c + c**n,                  # wa_gaps_at_the_edge_left_out
        (n - 1) * c**2,                              # wa_pairs
        2 * c * q + m * c * (1 - c**2),              # wa_words_at_an_edge
        v / n,                                       # wa_chance_of_one_word
        q + (n - 1) * q * c**2, c + (n - 1) * c, c + (n - 1) * q, c * q, before,
    ]
    return v if _clear(v, wrong + _givens(n, c)) else None


def _all_texts(n: int, light: F, heavy: F, w: F, before: F) -> F | None:
    """Checkpoint 3: gaps over texts with two kinds of masks; `w` is the share of the light ones."""
    mean = lambda f: w * f(light) + (1 - w) * f(heavy)
    gaps = lambda c: _gaps(n, c)
    v, c = mean(gaps), mean(lambda c: c)
    wrong = [
        gaps(c),                                     # wa_average_chance_first
        (gaps(light) + gaps(heavy)) / 2,             # wa_plain_mean
        gaps((light + heavy) / 2),                   # wa_plain_mean_of_the_chances
        (1 - w) * gaps(light) + w * gaps(heavy),     # wa_shares_swapped
        gaps(light) + gaps(heavy),                   # wa_no_shares
        gaps(light), gaps(heavy),                    # wa_as_before, wa_only_the_new_mask
        w * gaps(light), (1 - w) * gaps(heavy),      # wa_one_kind_missing
        mean(lambda c: (n - 1) * c * (1 - c)),       # wa_first_word_forgotten
        mean(lambda c: n * c * (1 - c)),             # wa_first_word_like_the_rest
        n * c, c,                                    # wa_words_not_gaps
        mean(lambda c: 2 * c**2 + (n - 2) * c**3),   # wa_words_without_a_clue
        mean(lambda c: c * gaps(c)) / c,             # wa_weighted_by_hidden_words
        mean(lambda c: 1 - c + (n - 1) * c * (1 - c)),  # wa_pieces_of_seen_words
        *(n * c * (1 - c) for c in (light, heavy)), *(c + n * c * (1 - c) for c in (light, heavy)),
        w * gaps(light) + gaps(heavy), gaps(light) + (1 - w) * gaps(heavy), 2 * v, v / 2, v / n, before, w, 1 - w,
    ]
    # and the two ways lie so far apart that the figure after it shows it
    return v if _clear(v, wrong + _givens(n, light) + _givens(n, heavy)) and gaps(c) - v >= F(1, 5) else None


def _givens(n: int, c: F) -> list[F]:
    """What somebody types without a thought: the givens, their halves, and small whole numbers."""
    return [F(0), F(1), F(1, 2), F(n), F(n, 2), F(n + 1, 2), F(n + 1, 2) * c, c, 1 - c, 1 / c, 1 / (1 - c)]


def _texts(chances) -> list[tuple[int, int]]:
    """Every length with every chance that passes checkpoints 1 and 2, mixed: neighbours differ in both."""
    good = []
    for turn in range(len(LENGTHS) * len(chances)):
        words, chance = LENGTHS[(turn + turn // len(chances)) % len(LENGTHS)], chances[turn % len(chances)]
        one = _no_clue(words, F(chance, 100))
        if one and _gaps_apart(words, F(chance, 100), one):
            good.append((words, chance))
    return good


def make(rng, index) -> dict:
    heavy_first = index % 2 == 0
    texts = _texts(HEAVY if heavy_first else LIGHT)
    words, chance = texts[index // 2 % len(texts)]  # no two variants have both the same, as long as there are enough
    for _ in range(1000):
        other = int(rng.choice(OTHER_LIGHT if heavy_first else OTHER_HEAVY))
        light_share = int(rng.choice(SHARES))
        light, heavy = sorted((chance, other))
        if light + heavy == 100 or heavy - light < 30:  # one chance is the rest of the other, or both are almost one
            continue
        before = _gaps(words, F(chance, 100))
        if _all_texts(words, F(light, 100), F(heavy, 100), F(light_share, 100), before):
            return {"words": words, "chance": chance, "other": other, "light_share": light_share}
    raise ValueError("no variant keeps every wrong answer out")
