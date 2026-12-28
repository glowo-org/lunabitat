def answer(p):
    # each slope with the other grey held still
    a, b, (k, q, r, _) = p["a"], p["b"], p["k"]
    return {"slopes": [2 * k * a + q * b, q * a + 2 * r * b]}
