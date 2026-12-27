"""Each dog goes to the box that fits it best, whatever the scores say."""
from fractions import Fraction

THRESHOLD = Fraction(3, 4)


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return Fraction(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


def answer(p):
    boxes = p["boxes"]
    best = {max(range(len(boxes)), key=lambda k: iou(boxes[k], d)) for d in p["dogs"]}
    return {"alarms": [k + 1 for k, b in enumerate(boxes) if k not in best or max(iou(b, d) for d in p["dogs"]) < THRESHOLD]}
