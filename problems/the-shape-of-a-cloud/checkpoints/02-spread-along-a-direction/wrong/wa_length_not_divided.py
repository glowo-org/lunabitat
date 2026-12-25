# The whole vector is used in place of the direction of length 1: w^T C w, which is |w|^2 times
# too large.
def answer(p):
    (a, b), (_, c) = p["C"]
    out = {}
    for name, w in (("var1", p["w1"]), ("var2", p["w2"])):
        out[name] = a * w[0] * w[0] + 2 * b * w[0] * w[1] + c * w[1] * w[1]
    return out
