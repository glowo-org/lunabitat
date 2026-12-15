"""The system for A is set up with the two given points as the rows of a matrix, one under the
other, where they belong side by side as columns: A R = [w1 w2] with R = [u1 u2]^T is solved
for A. The corner is kept right."""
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
    u, v, wu, wv, q = p["u1"], p["u2"], p["w1"], p["w2"], p["corner"]
    # R = [[u0, u1], [v0, v1]], and A = [w1 w2] R^-1
    det = Fraction(u[0] * v[1] - u[1] * v[0])
    inverse = [[v[1] / det, -u[1] / det], [-v[0] / det, u[0] / det]]
    W = [[wu[0], wv[0]], [wu[1], wv[1]]]
    A = [[float(sum(W[i][k] * inverse[k][j] for k in range(2))) for j in range(2)] for i in range(2)]
    return {"A": A, "q": [q[0] * a1[r] + q[1] * a2[r] for r in range(2)]}
