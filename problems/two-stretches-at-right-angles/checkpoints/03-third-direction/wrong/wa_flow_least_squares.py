# The flow of *Lucas-Kanade Flow*, least squares on the same T: the upper left 2x2 block times (u, v)
# is minus the first two entries of the last column. It is the flow of q3 only when lambda_3 = 0. The
# eigenvector and the eigenvalues are right.
def answer(p):
    a, b, T = p["u1"], p["u2"], p["T"]
    q3 = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    det = T[0][0] * T[1][1] - T[0][1] * T[1][0]
    r, s = -T[0][2], -T[1][2]
    flow = [(r * T[1][1] - s * T[0][1]) / det, (T[0][0] * s - T[1][0] * r) / det]
    return {"q3": q3, "lams": [p["tl1"], p["tl2"], p["tl3"]], "flow": flow}
