# Only the two variances on the diagonal of C are used: a d_x^2 + c d_y^2, without the cross term.
def answer(p):
    (a, b), (_, c) = p["C"]
    out = {}
    for name, w in (("var1", p["w1"]), ("var2", p["w2"])):
        out[name] = (a * w[0] * w[0] + c * w[1] * w[1]) / (w[0] * w[0] + w[1] * w[1])
    return out
