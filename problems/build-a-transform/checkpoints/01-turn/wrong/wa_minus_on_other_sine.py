# The minus sign on the other sine: the matrix of the turn in the opposite sense (the inverse
# rotation). It is also what comes out when the direction of y is not looked at. The turned point
# is kept right.
import math


def answer(p):
    turn = p["turn"]
    towards_y = "counter-clockwise" if turn["frame"] == "paper" else "clockwise"
    t = math.radians(turn["deg"] if turn["sense"] == towards_y else -turn["deg"])
    c, s = math.cos(t), math.sin(t)
    k = turn["point"]
    return {"R": [[c, s], [-s, c]],
            "k": [k[0] * c - k[1] * s, k[0] * s + k[1] * c]}
