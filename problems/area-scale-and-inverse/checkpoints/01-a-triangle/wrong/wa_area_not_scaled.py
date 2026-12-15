# The determinant is right but not used: the signed area of the triangle P, Q, R itself is given
# for the area of its image, as if the warp only moved the triangle.
from fractions import Fraction


def answer(p):
    warp = p["warp"]
    (a, b), (c, d) = warp["A"]
    P, Q, R = warp["P"], warp["Q"], warp["R"]
    u, w = (Q[0] - P[0], Q[1] - P[1]), (R[0] - P[0], R[1] - P[1])
    return {"det": a * d - b * c, "area": float(Fraction(u[0] * w[1] - u[1] * w[0], 2))}
