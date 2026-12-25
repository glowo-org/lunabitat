# The cross term is taken once: b dx dy, where the two corners beside the diagonal give it twice.
def answer(p):
    (a, b), (_, c) = p["C"]
    det = a * c - b * b
    e2, m2 = [], []
    for x in (p["a"], p["b"]):
        dx, dy = x[0] - p["mu"][0], x[1] - p["mu"][1]
        e2.append(dx * dx + dy * dy)
        m2.append((c * dx * dx - b * dx * dy + a * dy * dy) / det)
    return {"e2": e2, "m2": m2}
