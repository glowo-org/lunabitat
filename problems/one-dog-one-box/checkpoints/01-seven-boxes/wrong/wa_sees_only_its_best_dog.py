"""A box looks only at the dog it overlaps most: when that one is claimed, the box is marked although it fits the free dog beside it."""
from fractions import Fraction

THRESHOLD = Fraction(1, 2)


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return Fraction(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


def answer(p):
    claimed, out = set(), []
    for k, b in enumerate(p["boxes"], 1):
        j = max(range(3), key=lambda j: iou(b, p["dogs"][j]))
        if j in claimed or iou(b, p["dogs"][j]) < THRESHOLD:
            out.append(k)
        else:
            claimed.add(j)
    return {"alarms": out}
