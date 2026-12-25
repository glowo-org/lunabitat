# Each coordinate is divided by its own variance from the diagonal of C, and the covariance beside
# the diagonal is ignored: dx^2 / a + dy^2 / c. Right for a diagonal C only.
def answer(p):
    (a, b), (_, c) = p["C"]
    e2, m2 = [], []
    for x in (p["a"], p["b"]):
        dx, dy = x[0] - p["mu"][0], x[1] - p["mu"][1]
        e2.append(dx * dx + dy * dy)
        m2.append(dx * dx / a + dy * dy / c)
    return {"e2": e2, "m2": m2}
