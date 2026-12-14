from fractions import Fraction


def answer(p):
    """A linear map keeps combinations. e_1 and e_2 are combinations of the two given points
    (two small equations each, solved here by Cramer's rule), so each lands on the same
    combination of the two given images. The two landing points, side by side, are the columns of
    A, and the corner Q = q1 e_1 + q2 e_2 lands on q1 (column 1) + q2 (column 2)."""
    u, v, wu, wv, q = p["u1"], p["u2"], p["w1"], p["w2"], p["corner"]
    det = u[0] * v[1] - u[1] * v[0]
    columns = []
    for e in ([1, 0], [0, 1]):
        alpha = Fraction(e[0] * v[1] - e[1] * v[0], det)     # e = alpha u + beta v
        beta = Fraction(u[0] * e[1] - u[1] * e[0], det)
        columns.append([alpha * wu[r] + beta * wv[r] for r in range(2)])
    a1, a2 = columns
    return {"A": [[float(a1[0]), float(a2[0])],
                  [float(a1[1]), float(a2[1])]],
            "q": [float(q[0] * a1[r] + q[1] * a2[r]) for r in range(2)]}
