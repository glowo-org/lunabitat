"""The landing points of e_1 and e_2 are found, then written into the matrix one under the other,
as rows: the transposed A. The corner is kept right (found from the two landing points directly)."""
from fractions import Fraction


def landing_points(p):
    u, v, wu, wv = p["u1"], p["u2"], p["w1"], p["w2"]
    det = u[0] * v[1] - u[1] * v[0]
    out = []
    for e in ([1, 0], [0, 1]):
        alpha = Fraction(e[0] * v[1] - e[1] * v[0], det)
        beta = Fraction(u[0] * e[1] - u[1] * e[0], det)
        out.append([float(alpha * wu[r] + beta * wv[r]) for r in range(2)])
    return out


def answer(p):
    a1, a2 = landing_points(p)
    q = p["corner"]
    return {"A": [list(a1), list(a2)], "q": [q[0] * a1[r] + q[1] * a2[r] for r in range(2)]}
