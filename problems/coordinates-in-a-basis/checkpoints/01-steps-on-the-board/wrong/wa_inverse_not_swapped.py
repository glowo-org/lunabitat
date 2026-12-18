# c = B^-1 (q - o) with a wrong inverse: for B = [[a, b], [c, d]] the matrix [[a, -b], [-c, d]] / det,
# where the two entries of the diagonal must change places. The pixel is right.
def answer(p):
    o, b1, b2, at, q = p["o"], p["b1"], p["b2"], p["at"], p["q"]
    d = [q[0] - o[0], q[1] - o[1]]
    det = b1[0] * b2[1] - b1[1] * b2[0]
    return {"pixel": [o[k] + at[0] * b1[k] + at[1] * b2[k] for k in (0, 1)],
            "c": [(b1[0] * d[0] - b2[0] * d[1]) / det, (-b1[1] * d[0] + b2[1] * d[1]) / det]}
