"""The two given images copied into the matrix as its columns, as if the two given points were
e_1 and e_2. The corner is kept right."""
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
    wu, wv, q = p["w1"], p["w2"], p["corner"]
    return {"A": [[wu[0], wv[0]], [wu[1], wv[1]]], "q": [q[0] * a1[r] + q[1] * a2[r] for r in range(2)]}
