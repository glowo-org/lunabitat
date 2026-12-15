"""The dot product divided by the squared lengths, u.u and v.v, without their square roots."""
import math


def answer(p):
    V = p[p["angle_at"]]
    X, Y = (p[n] for n in "ABC" if n != p["angle_at"])
    u = [x - v for x, v in zip(X, V)]
    v = [y - v for y, v in zip(Y, V)]
    dot = sum(a * b for a, b in zip(u, v))
    uu, vv = sum(a * a for a in u), sum(b * b for b in v)
    return {"angle": math.degrees(math.acos(dot / (uu * vv)))}
