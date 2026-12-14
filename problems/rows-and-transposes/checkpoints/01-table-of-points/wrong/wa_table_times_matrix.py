# "The shapes fit": the table is multiplied by M as it stands, Q = P M. Row i is then p_i dotted
# with the columns of M, which is the point M^T p_i: every point went through the transposed map.
def answer(p):
    M, P = p["M"], p["P"]
    return {"Q": [[sum(point[r] * M[r][c] for r in range(2)) for c in range(2)] for point in P]}
