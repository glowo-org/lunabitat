"""Goes down each column by itself: the first box that reaches 1/2 there is a find, even if it is one for another dog already."""
from fractions import Fraction

THRESHOLD = Fraction(1, 2)


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return Fraction(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


def answer(p):
    finds = {next((k for k, b in enumerate(p["boxes"], 1) if iou(b, d) >= THRESHOLD), None) for d in p["dogs"]}
    return {"alarms": [k for k in range(1, len(p["boxes"]) + 1) if k not in finds]}
