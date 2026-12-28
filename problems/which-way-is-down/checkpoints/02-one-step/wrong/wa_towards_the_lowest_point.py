"""The right length, but straight towards the lowest point."""
import math


def gradient(p, at):
    """The slopes in w1 and w2 at a place of the map: a bowl whose two axes are turned by `tilt`."""
    t = math.radians(p["tilt"])
    along, across = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
    d = [x - c for x, c in zip(at, p["centre"])]
    u, v = (d[0] * e[0] + d[1] * e[1] for e in (along, across))
    return [p["flat"] * u * a + p["steep"] * v * b for a, b in zip(along, across)]


def parts(p):
    """Per start: the place, the way straight down (length 1), the slope, and the distance between the two lines around it."""
    for at in p["starts"]:
        g = gradient(p, at)
        slope = math.hypot(*g)
        yield at, [-x / slope for x in g], slope, p["gap"] / slope


def go(at, way, far):
    return [x + far * w for x, w in zip(at, way)]


def answer(p):
    out = []
    for at, way, slope, across in parts(p):
        to = [c - x for c, x in zip(p["centre"], at)]
        out.append(go(at, [x / math.hypot(*to) for x in to], p["rate"] * slope))
    return {"land": out}
