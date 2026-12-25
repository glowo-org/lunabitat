# mu is not subtracted: both distances are measured from the centre of the image.
def answer(p):
    (a, b), (_, c) = p["C"]
    det = a * c - b * b
    e2, m2 = [], []
    for x in (p["a"], p["b"]):
        dx, dy = x
        e2.append(dx * dx + dy * dy)
        m2.append((c * dx * dx - 2 * b * dx * dy + a * dy * dy) / det)
    return {"e2": e2, "m2": m2}
