# d^T C d in place of d^T C^-1 d: the step is multiplied by the spread where it must be divided.
def answer(p):
    (a, b), (_, c) = p["C"]
    e2, m2 = [], []
    for x in (p["a"], p["b"]):
        dx, dy = x[0] - p["mu"][0], x[1] - p["mu"][1]
        e2.append(dx * dx + dy * dy)
        m2.append(a * dx * dx + 2 * b * dx * dy + c * dy * dy)
    return {"e2": e2, "m2": m2}
