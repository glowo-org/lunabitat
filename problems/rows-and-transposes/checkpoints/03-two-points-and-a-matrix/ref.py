def answer(p):
    """x'^T F x is x' . (F x); with x' kept it is (F^T x') . x: the entries of l are the columns
    of F dotted with x'."""
    F, x, xp = p["F"], p["x1"], p["x2"]
    s = sum(xp[i] * F[i][j] * x[j] for i in range(3) for j in range(3))
    return {"s": s, "l": [sum(F[i][j] * xp[i] for i in range(3)) for j in range(3)]}  # F^T x'
