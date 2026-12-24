from fractions import Fraction


def edges(p):
    """The origin of the marker and its two edges in the image, from what the page gives: the edges
    themselves, or three corners, whose differences they are."""
    if p["given"] == "corners":
        o, p1, p2 = p["corners"]
        return o, [p1[0] - o[0], p1[1] - o[1]], [p2[0] - o[0], p2[1] - o[1]]
    return p["o"], p["e1"], p["e2"]


def coordinates(e1, e2, d):
    """(c1, c2) with c1 e1 + c2 e2 = d: the two equations solved by Cramer's rule, in fractions."""
    det = e1[0] * e2[1] - e1[1] * e2[0]
    return [Fraction(d[0] * e2[1] - d[1] * e2[0], det), Fraction(e1[0] * d[1] - e1[1] * d[0], det)]


def answer(p):
    o, e1, e2 = edges(p)
    q, at = p["q"], [Fraction(v) for v in p["at"]]                # the marker point holds halves: exact
    c = coordinates(e1, e2, [q[0] - o[0], q[1] - o[1]])           # E c = q - o
    pixel = [o[k] + at[0] * e1[k] + at[1] * e2[k] for k in (0, 1)]  # o + E (at)
    return {"c": [float(v) for v in c], "pixel": [float(v) for v in pixel]}
