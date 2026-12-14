import math


def angle_at(p, name):
    """The angle between the two arrows that leave the vertex `name`, in degrees."""
    V = p[name]
    X, Y = (p[n] for n in "ABC" if n != name)
    u = [x - v for x, v in zip(X, V)]
    v = [y - v for y, v in zip(Y, V)]
    dot = sum(a * b for a, b in zip(u, v))
    uu, vv = sum(a * a for a in u), sum(b * b for b in v)
    return math.degrees(math.acos(dot / math.sqrt(uu * vv)))


def answer(p):
    return {"angle": angle_at(p, p["angle_at"])}
