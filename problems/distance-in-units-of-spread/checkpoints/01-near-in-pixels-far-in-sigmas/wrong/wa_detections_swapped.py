# Right numbers in the wrong boxes: b first, then a.
def answer(p):
    (a, b), (_, c) = p["C"]
    det = a * c - b * b
    e2, m2 = [], []
    for x in (p["b"], p["a"]):
        dx, dy = x[0] - p["mu"][0], x[1] - p["mu"][1]
        e2.append(dx * dx + dy * dy)
        m2.append((c * dx * dx - 2 * b * dx * dy + a * dy * dy) / det)
    return {"e2": e2, "m2": m2}
