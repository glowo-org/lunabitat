"""The right formula at the wrong vertex: the two sides are taken where they meet at the next
vertex round the triangle (B for A, C for B, A for C), not at the one that is asked."""
import math


def answer(p):
    name = "ABC"[("ABC".index(p["angle_at"]) + 1) % 3]
    V = p[name]
    X, Y = (p[n] for n in "ABC" if n != name)
    u = [x - v for x, v in zip(X, V)]
    v = [y - v for y, v in zip(Y, V)]
    dot = sum(a * b for a, b in zip(u, v))
    uu, vv = sum(a * a for a in u), sum(b * b for b in v)
    return {"angle": math.degrees(math.acos(dot / math.sqrt(uu * vv)))}
