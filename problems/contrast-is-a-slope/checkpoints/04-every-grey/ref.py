def answer(p):
    return {"xk": (1 - (p["k"] - 1) / p["a"]) / 2}  # the slope at x is 1 + a (1 - 2x): set it to k
