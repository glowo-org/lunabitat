"""The right numbers, one of them in the wrong place: the formula half remembered, with no look at
where e_1 and e_2 land.

turn    the minus sign on the other sine: [[cos t, sin t], [-sin t, cos t]], the turn back.
mirror  the signs of a turn: [[cos 2s, -sin 2s], [sin 2s, cos 2s]], so e_2 is carried round with
        e_1 where it should be flipped.
shear   the factor in the other off-diagonal entry: the shear along the other axis."""
import math


def answer(p):
    up = -1                                                  # y points down
    if p["kind"] == "turn":
        t = math.radians(p["deg"]) * (up if p["sense"] == "counter-clockwise" else -up)
        return {"B": [[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]]}
    if p["kind"] == "mirror":
        s = math.radians(p["deg"]) * (up if p["slope"] == "rises" else -up)
        return {"B": [[math.cos(2 * s), -math.sin(2 * s)], [math.sin(2 * s), math.cos(2 * s)]]}
    if p["axis"] == "x":
        k = (p["slide"] if p["toward"] == "right" else -p["slide"]) / (up * p["dist"])
        return {"B": [[1, 0], [k, 1]]}
    k = up * (p["slide"] if p["toward"] == "up" else -p["slide"]) / p["dist"]
    return {"B": [[1, k], [0, 1]]}
