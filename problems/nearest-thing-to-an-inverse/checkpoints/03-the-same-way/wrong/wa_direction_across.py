def answer(p):
    """The direction of the rows of A, across the lines of sight: that is the one direction A+ can
    return, not the one it never returns."""
    A, b = p["S"], p["r"]
    total = sum(x * x for r in A for x in r)
    Ap = [[r[i] / total for r in A] for i in range(2)]
    return {"Ap": Ap, "X": [sum(a * x for a, x in zip(row, b)) for row in Ap], "d": list(A[0])}
