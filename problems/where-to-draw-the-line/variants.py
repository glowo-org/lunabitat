"""Variants of where-to-draw-the-line (F-011).

What varies: the scores of 16 photos, in hundredths, which 7 or 8 of them show a crack, and how many times as many
photos without a crack the second bridge has, 5 or 10. Half of the variants have 5, half have 10, and both go with 7
and with 8 cracks. With 6 cracks no order of the photos passes the rules below. Photos are numbered from the lowest
score; cut k stands between photo k - 1 and photo k, so that the photos from k on raise an alarm. Everything the pages
ask for is a count or a fraction of small counts.

Two neighbouring scores are always 0.05 to 0.07 apart, everywhere on the strip: wide enough to put a cut between
them by hand, and no gap shows by its width that it is an answer.

Which photos show a crack is drawn again until each of the three wishes names one cut alone, no wrong method finds
all three, and what the last page says about the second bridge is true; each rule below names what it is there for.
This file reads no other file of the problem, so the variants stay the same when a reference or a wrong answer is
edited or added.
"""
COUNT = 30
PHOTOS = 16
TIMES = (5, 10)   # on the second bridge, photos without a crack for each one of the first
APART = 0.045     # a wrong point is this far from the right one in checkpoint 2, where 0.025 passes


def _cuts(crack):
    """For each cut k: the cracks found, the false alarms."""
    found = [sum(crack[k:]) for k in range(PHOTOS + 1)]
    return found, [PHOTOS - k - f for k, f in enumerate(found)]


def _wishes(crack):
    """The cuts A, B and C, or None where a wish cannot be met or a rule does not hold."""
    found, false = _cuts(crack)
    total, cuts = found[0], range(PHOTOS + 1)
    enough = [k for k in cuts[:-1] if 3 * found[k] >= 2 * (found[k] + false[k])]
    if not enough:
        return None
    a, b, c = max(k for k in cuts if found[k] == total), min(k for k in cuts if false[k] == 0), enough[0]
    fine = [
        0 < a < c < b,                                  # three different places, and the lowest photo is no crack
        found[b] >= 2 and found[b] < found[c] < total,  # from A to C to B, each finds fewer cracks
        false[a] >= 4,                                  # the last crack has a price
        crack[c] == 1,                                  # "the most cracks" then names C alone: no higher cut finds as many
        any(3 * found[k] < 2 * (found[k] + false[k]) for k in range(c, b)),       # wa_stop_at_the_first_dip
        found[c] - false[c] < max(t - w for t, w in zip(found, false)),            # wa_most_accurate_cut, wa_most_accurate_cut_lowest: no tie
        max(k for k in cuts if 3 * found[k] >= 2 * total) != c,                    # wa_two_of_three_cracks
    ]
    return (a, b, c) if all(fine) else None


def _points_apart(crack, cuts, times):
    """Checkpoint 2: a wrong place of C' is far enough from the reference, and A' and C' need two heights."""
    found, false = _cuts(crack)
    heights = [found[k] / (found[k] + times * false[k]) for k in (cuts[0], cuts[2])]
    if abs(heights[0] - heights[1]) < 0.06:  # else one guessed height, a little above 0, passes for both
        return False
    t, f, total = found[cuts[2]], false[cuts[2]], found[0]
    there, here, recall = t / (t + times * f), t / (t + f), t / total
    wrong = [
        (recall, here),                                # wa_nothing_moves
        (recall, here / times),                        # wa_precision_divided
        (recall * there, here),                        # wa_recall_falls_instead
        (recall / times, there),                       # wa_recall_falls_too
        (there, recall),                               # wa_axes_swapped
        (recall, times * t / (times * t + f)),         # wa_more_cracks
        (recall, 0), (0, 0), (1, 1), (0.5, 0.5),       # left at an edge, a corner or in the middle
    ]
    return all(((x - recall) ** 2 + (y - there) ** 2) ** 0.5 >= APART for x, y in wrong)


def _last_page_holds(crack, cuts, times):
    """What the page after checkpoint 2 says of the second bridge."""
    found, false = _cuts(crack)
    pairs = [(t, w) for t, w in zip(found, false) if t]
    return (next(k for k, (t, w) in enumerate(pairs) if 3 * t >= 2 * (t + times * w)) == cuts[1]  # the repair team needs cut B there
            and all(3 * t / (t + times * w) <= 2 * t / (t + w) for t, w in pairs if w))           # the second curve is much lower


def _spread(index):
    """What each index asks for: the cracks, the factor, and how many cracks C and B find (None: as it comes). Most
    strips that pass the rules look alike from the top (three cracks, two photos without one, a crack), so the others
    are asked for: else whoever tries again would know the places of B and C before looking."""
    half = index // 2
    if index % 2 == 0:
        return 7, TIMES[half % 2], (6 if half % 4 < 2 else 4), None
    if half in (6, 13):
        return 8, TIMES[1 - half % 2], 7, None
    return 8, TIMES[1 - half % 2], 4, (2 if half % 8 in (2, 3) else 3)


def make(rng, index):
    cracks, times, c_finds, b_finds = _spread(index)
    while True:
        crack = [0] * PHOTOS
        # a higher score is more often a crack; the lowest scores can be one too
        weight = [1.12 ** k for k in range(PHOTOS)]
        for k in rng.choice(PHOTOS, cracks, replace=False, p=[w / sum(weight) for w in weight]):
            crack[int(k)] = 1
        cuts = _wishes(crack)
        if not cuts or sum(crack[cuts[2]:]) != c_finds or b_finds not in (None, sum(crack[cuts[1]:])):
            continue
        if _points_apart(crack, cuts, times) and _last_page_holds(crack, cuts, times):
            break
    while True:
        gaps = [int(g) for g in rng.integers(5, 8, PHOTOS - 1)]
        first = int(rng.integers(3, 9))
        if 90 <= first + sum(gaps) <= 96:
            break
    scores = [first + sum(gaps[:k]) for k in range(PHOTOS)]
    return {"scores": scores, "crack": crack, "cracks": cracks, "times": times}
