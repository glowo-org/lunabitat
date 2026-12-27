"""The false alarms at the threshold 3/4, as line numbers from 1."""
from fractions import Fraction

THRESHOLD = Fraction(3, 4)


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    both = max(w, 0) * max(h, 0)
    return Fraction(both, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)


def answer(p):
    free, alarms = list(p["dogs"]), []
    for line, box in enumerate(p["boxes"], 1):
        dog = max(free, key=lambda d: iou(box, d), default=None)
        if dog and iou(box, dog) >= THRESHOLD:
            free.remove(dog)
        else:
            alarms.append(line)
    return {"alarms": alarms}
