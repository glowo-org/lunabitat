def answer(p):
    """The eigenvalue of A^T A is taken for the singular value, without the square root: v u^T is
    divided by sigma^2. The answer is sigma times too small."""
    A, b = p["S"], p["r"]
    square = sum(x * x for r in A for x in r)
    Ap = [[r[i] / square ** 1.5 for r in A] for i in range(2)]
    w = A[0]
    return {"Ap": Ap, "X": [sum(a * x for a, x in zip(row, b)) for row in Ap], "d": [-w[1], w[0]]}
