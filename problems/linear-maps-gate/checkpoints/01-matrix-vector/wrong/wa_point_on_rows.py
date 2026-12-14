"""A is right, but the corner is multiplied from the wrong side (Q^T A): its coordinates are put
on the rows of A, so the "landing point" is that of the transposed map."""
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
    A = [[a1[0], a2[0]], [a1[1], a2[1]]]
    q = p["corner"]
    return {"A": A, "q": [q[0] * A[0][c] + q[1] * A[1][c] for c in range(2)]}
