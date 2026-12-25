# The division the wrong way round: the last entry over each of the first two, frames per pixel
# where pixels per frame were asked. The eigenvector and the eigenvalues are right.
def answer(p):
    a, b, T = p["u1"], p["u2"], p["T"]
    q3 = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    lam3 = sum(T[2][j] * q3[j] for j in range(3)) / q3[2]
    return {"q3": q3, "lams": [p["tl1"], p["tl2"], lam3], "flow": [q3[2] / q3[0], q3[2] / q3[1]]}
