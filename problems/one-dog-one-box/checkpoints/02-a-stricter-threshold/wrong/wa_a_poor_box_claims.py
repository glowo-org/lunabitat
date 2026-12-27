"""A box below the threshold is marked, but it still takes the dog it overlaps most away from the later boxes."""
from fractions import Fraction

THRESHOLD = Fraction(3, 4)


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return Fraction(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


def answer(p):
    claimed, out = set(), []
    for k, b in enumerate(p["boxes"], 1):
        free = [j for j in range(3) if j not in claimed]
        j = max(free, key=lambda j: iou(b, p["dogs"][j]), default=None)
        if j is None or iou(b, p["dogs"][j]) < THRESHOLD:
            out.append(k)
        if j is not None and iou(b, p["dogs"][j]) > 0:
            claimed.add(j)
    return {"alarms": out}
