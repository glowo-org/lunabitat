# Cosine and sine exchanged: e_1 is sent to (sin t, cos t) and e_2 to (-cos t, sin t). The turned
# point is kept right.
import math


def answer(p):
    turn = p["turn"]
    towards_y = "counter-clockwise" if turn["frame"] == "paper" else "clockwise"
    t = math.radians(turn["deg"] if turn["sense"] == towards_y else -turn["deg"])
    c, s = math.cos(t), math.sin(t)
    k = turn["point"]
    return {"R": [[s, -c], [c, s]],
            "k": [k[0] * c - k[1] * s, k[0] * s + k[1] * c]}
