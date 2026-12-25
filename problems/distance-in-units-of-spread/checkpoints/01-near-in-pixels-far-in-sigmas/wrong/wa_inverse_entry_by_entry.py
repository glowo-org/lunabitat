# "The inverse" taken entry by entry, 1 / C as numpy would compute it: [[1/a, 1/b], [1/b, 1/c]].
def answer(p):
    (a, b), (_, c) = p["C"]
    e2, m2 = [], []
    for x in (p["a"], p["b"]):
        dx, dy = x[0] - p["mu"][0], x[1] - p["mu"][1]
        e2.append(dx * dx + dy * dy)
        m2.append(dx * dx / a + 2 * dx * dy / b + dy * dy / c)
    return {"e2": e2, "m2": m2}
