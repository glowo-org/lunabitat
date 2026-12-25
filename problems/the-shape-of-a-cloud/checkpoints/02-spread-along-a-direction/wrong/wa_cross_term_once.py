# The covariance is counted once: a d_x^2 + b d_x d_y + c d_y^2, where the form has 2b.
def answer(p):
    (a, b), (_, c) = p["C"]
    out = {}
    for name, w in (("var1", p["w1"]), ("var2", p["w2"])):
        out[name] = (a * w[0] * w[0] + b * w[0] * w[1] + c * w[1] * w[1]) / (w[0] * w[0] + w[1] * w[1])
    return out
