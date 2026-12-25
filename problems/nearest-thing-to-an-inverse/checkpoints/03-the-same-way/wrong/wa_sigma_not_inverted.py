def answer(p):
    """V Sigma^T U^T in place of V Sigma+ U^T: the singular value is not turned into 1 / sigma, and
    what comes out is the transpose of A."""
    A, b = p["S"], p["r"]
    At = [[r[0] for r in A], [r[1] for r in A]]
    w = A[0]
    return {"Ap": At, "X": [sum(a * x for a, x in zip(row, b)) for row in At], "d": [-w[1], w[0]]}
