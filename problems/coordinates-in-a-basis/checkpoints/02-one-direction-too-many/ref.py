from fractions import Fraction


def coordinates(b1, b2, d):
    """(c1, c2) with c1 b1 + c2 b2 = d: the two equations solved by Cramer's rule, in fractions."""
    det = b1[0] * b2[1] - b1[1] * b2[0]
    return [Fraction(d[0] * b2[1] - d[1] * b2[0], det), Fraction(b1[0] * d[1] - b1[1] * d[0], det)]


def answer(p):
    o, b1, b2, b3, q, t = p["o"], p["b1"], p["b2"], p["b3"], p["q"], p["t"]
    dep = coordinates(b1, b2, b3)  # b3 = alpha b1 + beta b2
    # q - o - t b3 = r1 b1 + r2 b2: what is left of the way once the t steps along b3 are taken
    rest = [q[k] - o[k] - t * b3[k] for k in (0, 1)]
    r = coordinates(b1, b2, rest)
    return {"dep": [float(v) for v in dep], "recipe": [float(r[0]), float(r[1]), t]}
