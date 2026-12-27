"""Keeps the marks of the threshold 1/2 and adds the boxes that do not reach 3/4."""
from fractions import Fraction

THRESHOLD = Fraction(3, 4)


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return Fraction(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


def alarms(p, threshold=THRESHOLD, order=None):
    free, out = [0, 1, 2], []
    for k in order or range(len(p["boxes"])):
        j = max(free, key=lambda j: iou(p["boxes"][k], p["dogs"][j]), default=None)
        if j is not None and iou(p["boxes"][k], p["dogs"][j]) >= threshold:
            free.remove(j)
        else:
            out.append(k + 1)
    return sorted(out)


def answer(p):
    loose = [k for k, b in enumerate(p["boxes"], 1) if max(iou(b, d) for d in p["dogs"]) < THRESHOLD]
    return {"alarms": sorted({*alarms(p, Fraction(1, 2)), *loose})}
