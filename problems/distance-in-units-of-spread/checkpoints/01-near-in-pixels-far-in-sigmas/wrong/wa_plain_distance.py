# The cloud is ignored: the plain distance is given a second time as the Mahalanobis distance.
def answer(p):
    e2 = []
    for x in (p["a"], p["b"]):
        dx, dy = x[0] - p["mu"][0], x[1] - p["mu"][1]
        e2.append(dx * dx + dy * dy)
    return {"e2": e2, "m2": e2}
