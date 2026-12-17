from fractions import Fraction


def coordinates(b1, b2, d):
    """(c1, c2) with c1 b1 + c2 b2 = d: the two equations solved by Cramer's rule, in fractions."""
    det = b1[0] * b2[1] - b1[1] * b2[0]
    return [Fraction(d[0] * b2[1] - d[1] * b2[0], det), Fraction(b1[0] * d[1] - b1[1] * d[0], det)]


def answer(p):
    o, b1, b2, at, q = p["o"], p["b1"], p["b2"], p["at"], p["q"]
    pixel = [o[k] + at[0] * b1[k] + at[1] * b2[k] for k in (0, 1)]  # o + B (at)
    c = coordinates(b1, b2, [q[0] - o[0], q[1] - o[1]])             # B c = q - o
    return {"pixel": pixel, "c": [float(v) for v in c]}
