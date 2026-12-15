"""The right pattern with the wrong numbers in it.

turn    cos and sin exchanged: e_1 is sent to (sin t, cos t) and e_2 to (-cos t, sin t).
mirror  the line's own angle where twice that angle belongs: e_1 is sent onto the mirror line
        instead of across it.
shear   the ratio upside down: the distance of the named point from the axis divided by its
        slide."""
import math


def answer(p):
    up = -1                                                  # y points down
    if p["kind"] == "turn":
        t = math.radians(p["deg"]) * (up if p["sense"] == "counter-clockwise" else -up)
        return {"B": [[math.sin(t), -math.cos(t)], [math.cos(t), math.sin(t)]]}
    if p["kind"] == "mirror":
        s = math.radians(p["deg"]) * (up if p["slope"] == "rises" else -up)
        return {"B": [[math.cos(s), math.sin(s)], [math.sin(s), -math.cos(s)]]}
    if p["axis"] == "x":
        k = (up * p["dist"]) / (p["slide"] if p["toward"] == "right" else -p["slide"])
        return {"B": [[1, k], [0, 1]]}
    k = p["dist"] / (up * (p["slide"] if p["toward"] == "up" else -p["slide"]))
    return {"B": [[1, 0], [k, 1]]}
