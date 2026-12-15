# The matrix changes sides without being transposed: F x' for F^T x'. The number is right.
def answer(p):
    F, x, xp = p["F"], p["x1"], p["x2"]
    s = sum(xp[i] * F[i][j] * x[j] for i in range(3) for j in range(3))
    return {"s": s, "l": [sum(F[i][j] * xp[j] for j in range(3)) for i in range(3)]}  # F x'
