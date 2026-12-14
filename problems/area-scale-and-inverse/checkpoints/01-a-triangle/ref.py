from fractions import Fraction


def answer(p):
    """det A is the signed area of the parallelogram on the columns of A, ad - bc, and every signed
    area is multiplied by it: the image of the triangle has det A times the triangle's signed area."""
    warp = p["warp"]
    (a, b), (c, d) = warp["A"]
    det = a * d - b * c
    P, Q, R = warp["P"], warp["Q"], warp["R"]
    u, w = (Q[0] - P[0], Q[1] - P[1]), (R[0] - P[0], R[1] - P[1])
    triangle = Fraction(u[0] * w[1] - u[1] * w[0], 2)  # half the cross product of the two edges that leave P
    return {"det": det, "area": float(det * triangle)}
