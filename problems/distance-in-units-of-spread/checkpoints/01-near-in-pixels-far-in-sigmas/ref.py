def answer(p):
    """The plain distance is the length of d = p - mu. The Mahalanobis distance puts the inverse of C
    between the two copies of d: d^T C^-1 d, with C^-1 = [[c, -b], [-b, a]] / (a c - b^2)."""
    (a, b), (_, c) = p["C"]
    det = a * c - b * b
    e2, m2 = [], []
    for x in (p["a"], p["b"]):
        dx, dy = x[0] - p["mu"][0], x[1] - p["mu"][1]
        e2.append(dx * dx + dy * dy)
        m2.append((c * dx * dx - 2 * b * dx * dy + a * dy * dy) / det)
    return {"e2": e2, "m2": m2}
