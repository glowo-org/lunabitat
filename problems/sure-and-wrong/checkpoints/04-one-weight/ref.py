def photos(p):
    """(probability of a bird, 1 with a bird or 0 without, feature) of the two photos."""
    y, n, m = (1 if p["truth"] == "bird" else 0), p["sure"], p["mild"][0] / p["mild"][1]
    first = (1 / (n + 1) if y else n / (n + 1), y, p["x"])                  # sure and wrong
    return first, (1 / (m + 1) if y else m / (m + 1), 1 - y, p["x2"])       # right, but not sure


def answer(p):
    # prediction minus target, times what multiplies the weight on its way into the score
    lw, lw2 = [(q - y) * x for q, y, x in photos(p)]
    return {"lw": lw, "lw2": lw2}
