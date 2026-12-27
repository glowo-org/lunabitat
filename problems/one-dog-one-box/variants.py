"""Variants of one-dog-one-box (F-011).

What varies: a photo with three dogs, two of them side by side, and the seven boxes of a detector, from the highest
score down. Boxes are [x0, y0, x1, y1] in whole units of the photo, y downwards, so every IoU is an exact fraction;
the pages print it with two decimals. Dogs are named A, B, C from left to right.

Every scene is drawn from a list of roles (`MODES`, one after the other), so that the thought of each checkpoint is
there on every variant:
    near    fits both dogs of the pair at 1/2, and claims the one it overlaps more; at 3/4 it fits none
    between overlaps the dog of `near` most, comes after it, and fits the dog beside it at 1/2 (not at 3/4)
    better  the dog of `near` again, comes later and fits more closely, at 3/4 too
    beside  the dog beside it, at 3/4, after `between`
    poor    fits no dog at 1/2, and comes before the box that claims the dog it overlaps most
    good    the lone dog, at 3/4
    bush    on no dog at all
Only the order that the roles need is asked for; the rest of it is drawn.

`_fair` then draws again until no overlap is within 0.025 of a threshold, no box fits two dogs about equally well, and
no wrong method and no lazy way of marking gives the right lines. Each of these rules names the wrong answer it is
there for. This file reads no other file of the problem, so the variants stay the same when a reference or a wrong
answer is edited or added.
"""
from fractions import Fraction as F

COUNT = 30
WIDE, HIGH = 128, 56      # the photo; no box reaches above TOP
TOP = 9
HALF, STRICT = F(1, 2), F(3, 4)
MODES = [
    ("near", "between", "better", "poor lone", "good", "good", "bush"),
    ("near", "between", "better", "beside", "poor beside", "good", "good"),
    ("near", "between", "better", "better", "poor lone", "good", "bush"),
    ("near", "between", "better", "beside", "poor near", "good", "good"),
    ("near", "between", "better", "poor beside", "good", "good", "bush"),
]


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return F(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


# ---- the rule of the pages, and the wrong methods, as the set of lines (from 0) of the false alarms

def _alarms(m, t, order=None):
    claimed, out = set(), set()
    for k in order or range(len(m)):
        free = [j for j in range(3) if j not in claimed]
        j = max(free, key=lambda j: m[k][j]) if free else None
        if j is None or m[k][j] < t:
            out.add(k)
        else:
            claimed.add(j)
    return out


def _wrong(m, t):
    lines = range(len(m))
    best = [max(range(3), key=lambda j: r[j]) for r in m]
    loose = {k for k in lines if m[k][best[k]] < t}
    closest = {max(lines, key=lambda k: m[k][j]) for j in range(3)}
    first = {next((k for k in lines if best[k] == j and m[k][j] >= t), None) for j in range(3)}
    earliest = {next((k for k in lines if best[k] == j and m[k][j] > 0), None) for j in range(3)}
    return {
        "every_box_that_fits": loose,
        "best_fit_claims": loose | (set(lines) - closest),
        "sees_only_its_best_dog": set(lines) - first,
        "a_poor_box_claims": loose | (set(lines) - earliest),
        "lowest_score_first": _alarms(m, t, list(lines)[::-1]),
        "only_the_doubles": _alarms(m, t) - loose,
    }


def _wrong_with_two(m, t):
    """The wrong methods for a box that fits two dogs. At 3/4 no box does, so there they are no mistake."""
    lines = range(len(m))
    column = {next((k for k in lines if m[k][j] >= t), None) for j in range(3)}
    unused, every, left = set(), set(), set()              # the finds of each method
    for j in range(3):
        unused.add(next((k for k in lines if m[k][j] >= t and k not in unused), None))
    claimed, taken = set(), set()
    for k in lines:
        fits = [j for j in range(3) if m[k][j] >= t]
        if set(fits) - claimed:
            every.add(k)
            claimed |= set(fits)
        if set(fits) - taken:
            left.add(k)
            taken.add(min(set(fits) - taken))
    return {
        "first_in_each_column": set(lines) - column,
        "first_unused_in_each_column": set(lines) - unused,
        "claims_every_dog_it_fits": set(lines) - every,
        "first_free_dog_from_the_left": set(lines) - left,
    }


def _plain(r):
    """No overlap of a box is near a threshold, and the dog it overlaps most is plain to see."""
    top, second, _ = sorted(r, reverse=True)
    return all(abs(v - t) >= F(1, 40) for v in r for t in (HALF, STRICT)) and (top < F(1, 4) or top - second >= F(1, 25))


def _fair(m, scores):
    lines = set(range(7))
    half, strict = _alarms(m, HALF), _alarms(m, STRICT)
    if not (half - strict and strict - half and len(lines - strict) >= 2):
        return False                                       # one false alarm becomes a find, a find becomes a false alarm
    wrong_half, wrong_strict = _wrong(m, HALF) | _wrong_with_two(m, HALF), _wrong(m, STRICT)
    del wrong_strict["sees_only_its_best_dog"]             # at 3/4 no box fits two dogs, so there it is no mistake
    if half in wrong_half.values() or strict in wrong_strict.values():
        return False
    if strict in (half | strict, strict - half):           # wa_old_marks_stay, wa_only_the_new_ones
        return False
    low = [{k for k in lines if scores[k] < cut} for cut in range(20, 100, 5)]           # wa_low_scores
    order = sorted(lines, key=lambda k: max(m[k]))
    tight = [set(order[:n]) for n in range(1, 8)]                                        # the n loosest boxes
    ends = [set(range(n)) for n in range(1, 8)] + [set(range(n, 7)) for n in range(7)]   # the first n, the last n
    other = [{0, 2, 4, 6}, {1, 3, 5}]                                                    # every other line
    return not any(right in low + tight + ends + other for right in (half, strict))


# ---- drawing a scene

def _clear(b, others):
    """No side of `b` lies on the line of a side of another box where the two overlap or touch."""
    return not any(b[0] <= o[2] and o[0] <= b[2] and b[1] <= o[3] and o[1] <= b[3]
                   and ({b[0], b[2]} & {o[0], o[2]} or {b[1], b[3]} & {o[1], o[3]}) for o in others)


def _apart(q, b):
    """How far a point is from the outline of a box, along x or y, whichever is more; inside, to the nearest side."""
    (x, y), (x0, y0, x1, y1) = q, b
    if x0 <= x <= x1 and y0 <= y <= y1:
        return min(x - x0, x1 - x, y - y0, y1 - y)
    return max(x0 - x, x - x1, y0 - y, y - y1)


def _numbers_fit(boxes):
    """The number of a box stands in a ring on its outline. There is room for all seven: a point on each outline that is
    2 or more from the other outlines, and 5 or more from the points of the other boxes."""
    free = []
    for k, (x0, y0, x1, y1) in enumerate(boxes):
        rest = boxes[:k] + boxes[k + 1:]
        outline = [(x, y) for x in range(x0, x1 + 1) for y in (y0, y1)] + [(x, y) for y in range(y0, y1 + 1) for x in (x0, x1)]
        free.append([q for q in outline if all(_apart(q, b) >= 2 for b in rest)])
    free.sort(key=len)

    def place(k, taken):
        return k == len(free) or any(place(k + 1, [*taken, q]) for q in free[k]
                                     if all((q[0] - t[0]) ** 2 + (q[1] - t[1]) ** 2 >= 25 for t in taken))
    return place(0, [])


def _around(rng, middle, spread, fits):
    """A box near `middle`, each side moved by up to `spread`, that `fits`; None if none is found soon."""
    for _ in range(300):
        b = [int(c + d) for c, d in zip(middle, rng.integers(-spread, spread + 1, 4))]
        if b[2] - b[0] >= 10 and b[3] - b[1] >= 10 and b[0] >= 2 and b[1] >= TOP and b[2] <= WIDE - 2 and b[3] <= HIGH - 2 and fits(b):
            return b
    return None


def _scene(rng, roles):
    w = [int(v) for v in rng.integers(30, 38, 3)]
    h = [int(v) for v in rng.integers(24, 31, 3)]
    floor = [int(v) for v in rng.integers(46, 51, 3)]
    step = int(rng.integers(14, 20))                       # how far the second dog of the pair stands from the first
    pair_left = bool(rng.integers(0, 2))
    x = [int(rng.integers(6, 12)), 0, 0]
    if pair_left:
        x[1] = x[0] + step
        x[2] = WIDE - 7 - w[2] - int(rng.integers(0, 6))
        pair, lone = [0, 1], 2
    else:
        x[1] = WIDE - 7 - w[2] - step - int(rng.integers(0, 6))
        x[2] = x[1] + step
        pair, lone = [1, 2], 0
    dogs = [[x[j], floor[j] - h[j], x[j] + w[j], floor[j]] for j in range(3)]
    if not F(1, 5) <= iou(dogs[pair[0]], dogs[pair[1]]) <= F(9, 20):
        return None
    near, beside = [dogs[j] for j in (pair if rng.integers(0, 2) else pair[::-1])]
    alone = dogs[lone]
    gap = (max(dogs[j][2] for j in pair), alone[0]) if pair_left else (alone[2], min(dogs[j][0] for j in pair))
    boxes = []

    def fits(b, dog, low, high):
        """The overlap with its dog, and what a reader needs: `_plain`, and no side on a side of another box."""
        return F(low, 100) <= iou(b, dog) <= F(high, 100) and _plain([iou(b, d) for d in dogs]) and _clear(b, dogs + boxes)

    for role in roles:
        kind, _, whose = role.partition(" ")
        dog = {"near": near, "better": near, "beside": beside, "good": alone, "poor": {"near": near, "beside": beside}.get(whose, alone)}.get(kind)
        if kind == "near":
            b = _around(rng, dog, 9, lambda b: fits(b, dog, 55, 71) and F(53, 100) <= iou(b, beside) < iou(b, dog))
        elif kind == "poor":
            b = _around(rng, dog, 15, lambda b: fits(b, dog, 28, 46) and max(iou(b, d) for d in dogs) == iou(b, dog))
        elif kind == "between":
            middle = [(p + q) // 2 for p, q in zip(near, beside)]
            b = _around(rng, middle, 7, lambda b: fits(b, near, 53, 71) and F(53, 100) <= iou(b, beside) < iou(b, near))
        elif kind == "bush":                               # on the ground between the dogs, clear of them
            wide, high = int(rng.integers(14, 19)), int(rng.integers(12, 17))
            if gap[1] - gap[0] < wide + 6:
                return None
            left = int(rng.integers(gap[0] + 3, gap[1] - wide - 2))
            b = [left, 51 - high, left + wide, 51]
            if not _clear(b, dogs + boxes):
                return None
        else:                                              # better, beside, good
            b = _around(rng, dog, 4, lambda b: fits(b, dog, 78, 93))
        if b is None:
            return None
        boxes.append(b)
    return dogs, boxes


BEFORE = [("near", "between"), ("near", "better"), ("between", "beside"), ("poor lone", "good"), ("poor near", "near"),
          ("poor beside", "between")]


def _order(rng, roles):
    """The seven roles in an order in which `near` comes before `between` and `better`, and so on."""
    while True:
        order = [int(k) for k in rng.permutation(7)]
        at = {role: [n for n, k in enumerate(order) if roles[k] == role] for role in roles}
        if all(max(at[a]) < min(at[b]) for a, b in BEFORE if a in at and b in at):
            return order


def _scores(rng):
    """Seven scores in hundredths, at least 0.03 apart, from a high one to a low one."""
    while True:
        s = sorted((int(v) for v in rng.choice(range(31, 98), 7, replace=False)), reverse=True)
        if min(a - b for a, b in zip(s, s[1:])) >= 3 and s[0] >= 88 and s[-1] <= 50:
            return s


def make(rng, index):
    roles = MODES[index % len(MODES)]
    while True:
        scene = _scene(rng, roles)
        if not scene:
            continue
        dogs, boxes, scores = scene[0], [scene[1][k] for k in _order(rng, roles)], _scores(rng)
        if _fair([[iou(b, d) for d in dogs] for b in boxes], scores) and _numbers_fit(boxes):
            return {"dogs": dogs, "boxes": boxes, "scores": scores}
