"""A box claims every free dog it fits, not only the one it overlaps most."""
from fractions import Fraction

THRESHOLD = Fraction(1, 2)


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return Fraction(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


def answer(p):
    claimed, out = set(), []
    for k, b in enumerate(p["boxes"], 1):
        fits = {j for j, d in enumerate(p["dogs"]) if iou(b, d) >= THRESHOLD}
        if not fits - claimed:
            out.append(k)
        claimed |= fits
    return {"alarms": out}
