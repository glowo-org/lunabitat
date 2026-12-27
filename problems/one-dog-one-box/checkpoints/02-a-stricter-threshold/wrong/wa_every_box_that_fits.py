"""Every box that reaches 3/4 on some dog is taken for a find, also the second one on a dog."""
from fractions import Fraction

THRESHOLD = Fraction(3, 4)


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return Fraction(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


def answer(p):
    return {"alarms": [k for k, b in enumerate(p["boxes"], 1) if max(iou(b, d) for d in p["dogs"]) < THRESHOLD]}
