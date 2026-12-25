# The squared scores are added and divided by N - 1, the habit of np.var(ddof=1) and np.cov.
def answer(p):
    X = p["X"]
    out = {}
    for name, w in (("var1", p["w1"]), ("var2", p["w2"])):
        size = w[0] * w[0] + w[1] * w[1]
        out[name] = sum((w[0] * r[0] + w[1] * r[1]) ** 2 for r in X) / (size * (len(X) - 1))
    return out
