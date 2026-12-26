def answer(p):
    # the slope from x to x + h is 1 + a (1 - 2x) - a h
    m = 1 + p["a"] * (1 - 2 * p["x0"])
    return {"q1": m - p["a"] / 10, "q2": m - p["a"] / 100, "m": m}
