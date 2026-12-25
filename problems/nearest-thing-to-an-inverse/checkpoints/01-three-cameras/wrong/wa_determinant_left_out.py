def answer(p):
    """The 2x2 inverse of A^T A without the division by its determinant: entries swapped and signs
    changed, and nothing more."""
    A, b = p["A"], p["b"]
    g11 = sum(r[0] * r[0] for r in A)
    g12 = sum(r[0] * r[1] for r in A)
    g22 = sum(r[1] * r[1] for r in A)
    adj = [[g22, -g12], [-g12, g11]]
    Ap = [[adj[i][0] * r[0] + adj[i][1] * r[1] for r in A] for i in range(2)]
    return {"Ap": Ap, "X": [sum(Ap[i][j] * b[j] for j in range(3)) for i in range(2)]}
