# The two steps written as the rows of B, not as its columns: the transposed matrix, both ways.
def answer(p):
    o, b1, b2, at, q = p["o"], p["b1"], p["b2"], p["at"], p["q"]
    r1, r2 = [b1[0], b2[0]], [b1[1], b2[1]]  # the columns of the transposed matrix
    d = [q[0] - o[0], q[1] - o[1]]
    det = r1[0] * r2[1] - r1[1] * r2[0]
    return {"pixel": [o[k] + at[0] * r1[k] + at[1] * r2[k] for k in (0, 1)],
            "c": [(d[0] * r2[1] - d[1] * r2[0]) / det, (r1[0] * d[1] - r1[1] * d[0]) / det]}
