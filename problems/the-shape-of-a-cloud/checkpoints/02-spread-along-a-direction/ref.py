def answer(p):
    """The scores of the centred points along d = w / |w| are X d, and their variance is the mean of
    their squares, d^T C d = w^T C w / |w|^2."""
    (a, b), (_, c) = p["C"]
    out = {}
    for name, w in (("var1", p["w1"]), ("var2", p["w2"])):
        out[name] = (a * w[0] * w[0] + 2 * b * w[0] * w[1] + c * w[1] * w[1]) / (w[0] * w[0] + w[1] * w[1])
    return out
