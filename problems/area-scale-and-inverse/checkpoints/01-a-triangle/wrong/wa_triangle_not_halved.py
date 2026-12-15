# The cross product of the two edges taken for the triangle's area: that is the parallelogram,
# twice the triangle. The determinant is right, the area of the image is twice too large.
def answer(p):
    warp = p["warp"]
    (a, b), (c, d) = warp["A"]
    det = a * d - b * c
    P, Q, R = warp["P"], warp["Q"], warp["R"]
    u, w = (Q[0] - P[0], Q[1] - P[1]), (R[0] - P[0], R[1] - P[1])
    return {"det": det, "area": det * (u[0] * w[1] - u[1] * w[0])}
