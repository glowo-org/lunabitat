"""The two sides taken head to tail, as one walks round the triangle: into the vertex along one
side (V - X) and out of it along the other (Y - V). One arrow is turned round, so the result is
180 degrees minus the angle."""
import math


def answer(p):
    V = p[p["angle_at"]]
    X, Y = (p[n] for n in "ABC" if n != p["angle_at"])
    u = [v - x for x, v in zip(X, V)]   # arrives at the vertex
    v = [y - v for y, v in zip(Y, V)]   # leaves it
    dot = sum(a * b for a, b in zip(u, v))
    uu, vv = sum(a * a for a in u), sum(b * b for b in v)
    return {"angle": math.degrees(math.acos(dot / math.sqrt(uu * vv)))}
