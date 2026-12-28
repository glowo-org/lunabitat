"""The steepest way down is straight against the gradient."""
import math


def gradient(p, at):
    """The slopes in w1 and w2 at a place of the map: a bowl whose two axes are turned by `tilt`."""
    t = math.radians(p["tilt"])
    along, across = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
    d = [x - c for x, c in zip(at, p["centre"])]
    u, v = (d[0] * e[0] + d[1] * e[1] for e in (along, across))
    return [p["flat"] * u * a + p["steep"] * v * b for a, b in zip(along, across)]


def degrees(x, y):
    return math.degrees(math.atan2(y, x)) % 360


def answer(p):
    return {"down": [degrees(*(-x for x in gradient(p, at))) for at in p["places"]]}
