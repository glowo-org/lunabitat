import math


def answer(p):
    """The slip: e_1 and e_2 for the two directions and the columns of A for the half-axes, the longer
    column first."""
    (a, b), (c, d) = p["A"]
    pairs = sorted(([[1, 0], [a, c]], [[0, 1], [b, d]]), key=lambda q: -math.hypot(*q[1]))
    return {"v1": pairs[0][0], "v2": pairs[1][0], "a1": pairs[0][1], "a2": pairs[1][1]}
