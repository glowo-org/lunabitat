"""The direction of y is not looked at: everything is worked out as on squared paper, with y up,
though the page says that y points down. A turn then goes the other way round (the minus sign sits
on the other sine), a mirror line gets the opposite slope, and a shear factor the opposite sign."""
import math


def answer(p):
    up = 1                                                   # the mistake: y taken to point up
    if p["kind"] == "turn":
        t = math.radians(p["deg"]) * (up if p["sense"] == "counter-clockwise" else -up)
        e1 = [math.cos(t), math.sin(t)]
        e2 = [math.cos(t + math.pi / 2), math.sin(t + math.pi / 2)]
    elif p["kind"] == "mirror":
        s = math.radians(p["deg"]) * (up if p["slope"] == "rises" else -up)
        e1 = [math.cos(2 * s), math.sin(2 * s)]
        e2 = [math.cos(2 * s - math.pi / 2), math.sin(2 * s - math.pi / 2)]
    elif p["axis"] == "x":
        y = up * p["dist"]
        k = (p["slide"] if p["toward"] == "right" else -p["slide"]) / y
        e1, e2 = [1, 0], [k, 1]
    else:
        x = p["dist"]
        k = up * (p["slide"] if p["toward"] == "up" else -p["slide"]) / x
        e1, e2 = [1, k], [0, 1]
    return {"B": [[e1[0], e2[0]], [e1[1], e2[1]]]}
