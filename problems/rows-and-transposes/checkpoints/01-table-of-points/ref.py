def answer(p):
    """Row i of Q is M p_i: each entry is a row of M dotted with the point (so Q = P M^T)."""
    M, P = p["M"], p["P"]
    return {"Q": [[sum(M[r][c] * point[c] for c in range(2)) for r in range(2)] for point in P]}
