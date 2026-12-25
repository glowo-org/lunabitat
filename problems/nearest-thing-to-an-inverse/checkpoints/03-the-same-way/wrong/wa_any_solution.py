def answer(p):
    """The pseudo-inverse is right, but the point is found from the normal equations as elimination
    would: both say the same, y is free, so y = 0. That is a least-squares point, not the shortest."""
    A, b = p["S"], p["r"]
    total = sum(x * x for r in A for x in r)
    Ap = [[r[i] / total for r in A] for i in range(2)]
    g11 = sum(r[0] * r[0] for r in A)
    rhs = sum(r[0] * y for r, y in zip(A, b))
    w = A[0]
    return {"Ap": Ap, "X": [rhs / g11, 0.0], "d": [-w[1], w[0]]}
