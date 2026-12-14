"""A is right, but the corner's coordinates are put on the two given images, q1 w1 + q2 w2, as if
the given points were the basis vectors that the coordinates of Q count."""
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
    return {"A": [[a1[0], a2[0]], [a1[1], a2[1]]], "q": [q[0] * wu[r] + q[1] * wv[r] for r in range(2)]}
