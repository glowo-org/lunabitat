# The two products added: ad + bc. The area of the image is scaled by that number.
from fractions import Fraction


def answer(p):
    warp = p["warp"]
    (a, b), (c, d) = warp["A"]
    det = a * d + b * c
    P, Q, R = warp["P"], warp["Q"], warp["R"]
    u, w = (Q[0] - P[0], Q[1] - P[1]), (R[0] - P[0], R[1] - P[1])
    triangle = Fraction(u[0] * w[1] - u[1] * w[0], 2)
    return {"det": det, "area": float(det * triangle)}
