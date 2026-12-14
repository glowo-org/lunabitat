# The two products subtracted the other way round: bc - ad. That is the cross product of the
# columns with the second column first, the determinant with the opposite sign, and the area of
# the image follows it.
from fractions import Fraction


def answer(p):
    warp = p["warp"]
    (a, b), (c, d) = warp["A"]
    det = b * c - a * d
    P, Q, R = warp["P"], warp["Q"], warp["R"]
    u, w = (Q[0] - P[0], Q[1] - P[1]), (R[0] - P[0], R[1] - P[1])
    triangle = Fraction(u[0] * w[1] - u[1] * w[0], 2)
    return {"det": det, "area": float(det * triangle)}
