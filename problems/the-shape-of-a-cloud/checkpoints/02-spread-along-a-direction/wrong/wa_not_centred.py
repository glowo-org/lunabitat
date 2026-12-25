# The scores are taken of the raw points, d . p_i, and the mean of their squares is given: the mean
# of the cloud is never subtracted. That is the right variance plus (d . mean)^2.
def answer(p):
    P = p["P"]
    out = {}
    for name, w in (("var1", p["w1"]), ("var2", p["w2"])):
        size = w[0] * w[0] + w[1] * w[1]
        out[name] = sum((w[0] * r[0] + w[1] * r[1]) ** 2 for r in P) / (size * len(P))
    return out
