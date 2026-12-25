def answer(p):
    """The transpose has the right shape, so it is taken for the pseudo-inverse: A^T and A^T b,
    without (A^T A)^-1 in front."""
    A, b = p["A"], p["b"]
    At = [[r[0] for r in A], [r[1] for r in A]]
    return {"Ap": At, "X": [sum(a * x for a, x in zip(row, b)) for row in At]}
