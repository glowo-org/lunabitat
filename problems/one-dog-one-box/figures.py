"""Figures of one-dog-one-box (D-020), and the list whose lines are marked (D-031).

One look for one role on every page: a dog and the box drawn by hand around it are gray, a box of the detector is blue
with its line number in a ring on its outline, a find is green, a false alarm orange. Before an answer every box is
blue. In the tables of the pages after, a column stands for a dog: the cell where it is claimed is framed, and below it
the column is closed.

`show(p, lang)` gives the pages the numbers of the boxes they speak of.
"""
import math
from fractions import Fraction

from draw import Plane, canvas, rounded, row

NAMES = "ABC"
HALF, STRICT = Fraction(1, 2), Fraction(3, 4)
WORDS = {
    "en": {"score": "score", "box": "box", "find": "find", "alarm": "false alarm", "threshold": "threshold"},
    # "score" stands only in the heading of the list: in "điểm số", common monospace fonts set the accent of the last letter apart
    "vi": {"score": "điểm", "box": "hộp", "find": "phát hiện đúng", "alarm": "báo nhầm", "threshold": "ngưỡng"},
}
# a dog that looks to the right, in a box from (0, 0) to (1, 1), and touches all four sides of it
DOG = [(0, .16), (.05, .13), (.13, .36), (.60, .36), (.70, .20), (.72, 0), (.79, .08), (.87, .09), (1, .20), (.99, .28), (.87, .33),
       (.81, .46), (.80, .62), (.82, .95), (.86, 1), (.73, 1), (.70, .68), (.36, .66), (.28, .80), (.29, .95), (.33, 1), (.19, 1),
       (.17, .80), (.10, .60), (.10, .44)]
BUSH = [(0, 1), (.02, .62), (.14, .42), (.24, .46), (.34, .12), (.52, 0), (.68, .14), (.74, .40), (.90, .44), (1, .72), (.98, 1)]
FUR, LEAVES = ("#b4bac4", "#c9ced6"), "#d5dccf"
EXAMPLE = {"dogs": [[10, 20, 45, 49], [76, 22, 110, 49]], "bush": [54, 37, 66, 50],
           "boxes": [[8, 17, 47, 50], [73, 20, 92, 51], [14, 15, 51, 47], [52, 35, 68, 51], [72, 16, 115, 53]]}


# ---- the rule

def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return Fraction(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


def _overlaps(p):
    return [[iou(b, d) for d in p["dogs"]] for b in p["boxes"]]


def _claims(p, threshold):
    """For each box the number of the dog it claims, or None."""
    out = []
    for r in _overlaps(p):
        free = [j for j in range(len(r)) if j not in out]
        j = max(free, key=lambda j: r[j]) if free else None
        out.append(j if j is not None and r[j] >= threshold else None)
    return out


# ---- the photo

def _corners(box, shape=((0, 0), (1, 0), (1, 1), (0, 1)), mirror=False):
    x0, y0, x1, y1 = box
    return [(x0 + (1 - u if mirror else u) * (x1 - x0), y0 + v * (y1 - y0)) for u, v in shape]


def _apart(q, box):
    """How far a point is from the outline of a box."""
    x, y = q
    x0, y0, x1, y1 = box
    if x0 <= x <= x1 and y0 <= y <= y1:
        return min(x - x0, x1 - x, y - y0, y1 - y)
    return (max(x0 - x, 0, x - x1) ** 2 + max(y0 - y, 0, y - y1) ** 2) ** 0.5


def _letters(dogs, boxes):
    """For each dog a place for its letter: on its body, off the dog beside it, far from every outline."""
    out = []
    for j, (x0, y0, x1, y1) in enumerate(dogs):
        others = [d for i, d in enumerate(dogs) if i != j]
        spots = [(x0 + (x1 - x0) * u / 40, y0 + (y1 - y0) * v / 40) for u in range(6, 34) for v in range(16, 27)]
        spots = [q for q in spots if not any(a <= q[0] <= c and b <= q[1] <= d for a, b, c, d in others)]
        out.append(max(spots, key=lambda q: min(_apart(q, b) for b in [*boxes, *dogs])))
    return out


def rings(boxes, dogs, letters):
    """For each box a place on its outline for the ring with its number, far from the outlines of the other boxes, from
    the letters and from the rings before it. Returns the places and how much room the tightest of them has: the distance
    to the next outline, or half the distance to the next number, in units of the photo."""
    places = {}

    def room(k, q):
        rest = [_apart(q, b) for i, b in enumerate(boxes) if i != k]
        rest += [0.25 * _apart(q, b) + 2 for b in dogs]                 # crossing the dashed line of a dog is no harm
        return min(rest + [0.5 * math.dist(q, w) for w in [*(w for i, w in places.items() if i != k), *letters]])

    def spots(b):
        x0, y0, x1, y1 = b
        return ([(x0 + i / 2, y) for i in range(2 * (x1 - x0) + 1) for y in (y0, y1)]
                + [(x, y0 + i / 2) for i in range(2 * (y1 - y0) + 1) for x in (x0, x1)])

    # more room than for the ring itself is of no use: then the place nearest to the top left corner, where one looks first
    best = lambda k: max((min(round(room(k, q), 3), 3), -q[1] - 0.1 * q[0], q) for q in spots(boxes[k]))
    for k in sorted(range(len(boxes)), key=lambda k: best(k)[0]):  # the box with the least room chooses first
        places[k] = best(k)[2]
    for _ in range(3):                                                  # then each looks again, now that the others stand
        for k in places:
            places[k] = best(k)[2]
    return [places[k] for k in range(len(boxes))], min(room(k, q) for k, q in places.items())


def _photo(dogs, boxes, bush=None, colors=None, names=NAMES, wide=128, scale=4.7):
    top, high = 6, 56
    f = Plane(x=(0, wide), y=(top, high), y_down=True, scale=scale, pad=3)
    f.polygon([(0, top), (wide, top), (wide, high), (0, high)], "gray", opacity=0.05, stroke=False)
    f.polygon([(0, high - 12), (wide, high - 12), (wide, high), (0, high)], "gray", opacity=0.07, stroke=False)
    if bush:
        f.polygon(_corners(bush, BUSH), LEAVES, opacity=1, stroke=False)
    for j in sorted(range(len(dogs)), key=lambda j: dogs[j][3]):       # the dog that stands lower stands in front
        f.polygon(_corners(dogs[j], DOG, mirror=j % 2 == 1), FUR[j % 2], opacity=1, stroke=False)
    for d in dogs:
        f.polygon(_corners(d), "gray", opacity=0, width=1.3, dashed=True)
    letters = _letters(dogs, boxes) if names else []
    places, _ = rings(boxes, dogs, letters)
    colors = colors or ["blue"] * len(boxes)
    for b, color in zip(boxes, colors):
        f.window(b[:2], b[2:], color, width=2)
    for k, (q, color) in enumerate(zip(places, colors)):
        f.point(q, color=color, r=8, hollow=True)
        f.label(q, str(k + 1), color, upright=True)
    for q, name in zip(letters, names):
        f.label(q, name, "ink", upright=True)
    return f


def _bush(p):
    """The bush that a box without any dog was drawn around."""
    for b, r in zip(p["boxes"], _overlaps(p)):
        if not any(r):
            return [b[0] + 2, b[1] + 2, b[2] - 2, b[3]]
    return None


def two_dogs(p, lang="en"):
    return _photo(EXAMPLE["dogs"], EXAMPLE["boxes"], EXAMPLE["bush"], names="", wide=120)


def your_photo(p, lang="en"):
    return _photo(p["dogs"], p["boxes"], _bush(p))


# ---- the list

def boxes(p, lang="en"):
    """The heading and the lines that are marked: one box to a line."""
    W = WORDS[lang]
    wide = max(len(W["score"]), 4)
    return (f"{W['box']}\t{W['score']:<{wide}}    " + "   ".join(f"{n:<4}" for n in NAMES),
            "\n".join(f"{s / 100:<{wide}.2f}    " + "   ".join(rounded(v, 2) for v in r) for s, r in zip(p["scores"], _overlaps(p))))


def _table(p, threshold, W, title=None):
    """The list as a table: a column for each dog, gray below the cell where a box claims it, and the verdicts."""
    cw, ch, left, top = 56, 28, 34, 48 if title else 26
    m, claims = _overlaps(p), _claims(p, threshold)
    f = canvas(left + 3 * cw + 88, top + len(m) * ch + 4)
    won = [(i, j) for i, j in enumerate(claims) if j is not None]
    for i, j in won:
        x, y, end = left + j * cw, top + (i + 1) * ch, top + len(m) * ch
        if y < end:
            f.polygon([(x, y), (x + cw, y), (x + cw, end), (x, end)], "gray", opacity=0.13, stroke=False)
    f.matrix([[""] * 3 for _ in m], at=(left, top), cell=(cw, ch), fills={c: "green" for c in won}, strong=won, shade=0.08, brackets=False)
    f.note((left - 14, top - 12), W["box"], "gray")
    for j, n in enumerate(NAMES):
        f.label((left + (j + 0.5) * cw, top - 12), n, "ink", upright=True)
    for i, r in enumerate(m):
        y = top + (i + 0.5) * ch
        f.label((left - 14, y), str(i + 1), "ink", upright=True)
        for j, v in enumerate(r):
            closed = j in claims[:i]
            f.label((left + (j + 0.5) * cw, y), rounded(v, 2), "gray" if closed else "ink", upright=True)
        f.note((left + 3 * cw + 10, y), W["alarm" if claims[i] is None else "find"], "orange" if claims[i] is None else "green", anchor="start")
    if title:
        f.note((left + 1.5 * cw, 10), title, "ink")
    return f


def who_claims(p, lang="en"):
    return _table(p, HALF, WORDS[lang])


def both_thresholds(p, lang="en"):
    W = WORDS[lang]
    return row(_table(p, HALF, W, f"{W['threshold']} 1/2"), _table(p, STRICT, W, f"{W['threshold']} 3/4"), gap=16)


# ---- the numbers of the pages

def show(p, lang="en"):
    """`near` claims its dog at 1/2, `better` is the later box on this dog that fits it more closely and claims it at 3/4,
    `between` claims at 1/2 a dog that is not the one it overlaps most. `also` is a second box that turns into a find."""
    m, half, strict = _overlaps(p), _claims(p, HALF), _claims(p, STRICT)
    best = [max(range(3), key=lambda j: r[j]) for r in m]
    turned = [(k, half.index(strict[k])) for k in range(len(m)) if half[k] is None and strict[k] is not None]
    better, near = next((k, i) for k, i in turned if best[i] == half[i])
    between = next(k for k, j in enumerate(half) if j is not None and j != best[k])
    also = next((k for k, _ in turned if k != better), None)
    box = lambda k, *dogs: {"n": k + 1, "dog": NAMES[dogs[0]], "iou": rounded(m[k][dogs[0]], 2),
                            **({"other": NAMES[dogs[1]], "other_iou": rounded(m[k][dogs[1]], 2)} if dogs[1:] else {})}
    lines = " \\\\ ".join(" & ".join([str(k + 1), f"{s / 100:.2f}"] + [rounded(v, 2) for v in r])
                          for k, (s, r) in enumerate(zip(p["scores"], m)))
    return {"lines": lines, "near": box(near, half[near]), "better": box(better, half[near]),
            "between": box(between, best[between], half[between]),
            "also": None if also is None else box(also, strict[also]),
            "finds": sum(j is not None for j in strict), "count": len(m)}
