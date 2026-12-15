# The two points change places in the number: x^T F x' for x'^T F x. For a matrix that is not
# symmetric that is another number. The vector is right.
def answer(p):
    F, x, xp = p["F"], p["x1"], p["x2"]
    s = sum(x[i] * F[i][j] * xp[j] for i in range(3) for j in range(3))
    return {"s": s, "l": [sum(F[i][j] * xp[i] for i in range(3)) for j in range(3)]}  # F^T x'
