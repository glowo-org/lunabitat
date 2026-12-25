from fractions import Fraction


def answer(p):
    """P+ = P^T (P P^T)^-1, as the page defines it for a camera with independent rows, and the
    point P+ p for the pixel p."""
    P, pix = p["P"], p["pix"]
    g11 = sum(x * x for x in P[0])
    g12 = sum(x * y for x, y in zip(P[0], P[1]))
    g22 = sum(y * y for y in P[1])
    det = g11 * g22 - g12 * g12
    inv = [[Fraction(g22, det), Fraction(-g12, det)], [Fraction(-g12, det), Fraction(g11, det)]]
    Pp = [[P[0][k] * inv[0][j] + P[1][k] * inv[1][j] for j in range(2)] for k in range(3)]
    X = [Pp[k][0] * pix[0] + Pp[k][1] * pix[1] for k in range(3)]
    return {"Pp": [[float(x) for x in r] for r in Pp], "X": [float(x) for x in X]}
