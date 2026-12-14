# R is right, but the point is multiplied from the wrong side (K^T R): its coordinates are put on
# the rows of R, which turns it by the same angle the other way.
import math


def answer(p):
    turn = p["turn"]
    towards_y = "counter-clockwise" if turn["frame"] == "paper" else "clockwise"
    t = math.radians(turn["deg"] if turn["sense"] == towards_y else -turn["deg"])
    c, s = math.cos(t), math.sin(t)
    R = [[c, -s], [s, c]]
    k = turn["point"]
    return {"R": R, "k": [k[0] * R[0][col] + k[1] * R[1][col] for col in range(2)]}
