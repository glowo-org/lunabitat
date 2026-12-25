import math


def answer(p):
    """v u^T without the 1 / sigma: the two unit vectors are swapped and the stretch is forgotten.
    The answer is sigma times too large."""
    A, b = p["S"], p["r"]
    sigma = math.sqrt(sum(x * x for r in A for x in r))
    Ap = [[r[i] / sigma for r in A] for i in range(2)]
    w = A[0]
    return {"Ap": Ap, "X": [sum(a * x for a, x in zip(row, b)) for row in Ap], "d": [-w[1], w[0]]}
