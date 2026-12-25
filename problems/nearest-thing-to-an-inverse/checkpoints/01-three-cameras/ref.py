from fractions import Fraction


def answer(p):
    """A+ = (A^T A)^-1 A^T, as the page defines it for three cameras with independent columns, and
    the point A+ b."""
    A, b = p["A"], p["b"]
    g11 = sum(r[0] * r[0] for r in A)
    g12 = sum(r[0] * r[1] for r in A)
    g22 = sum(r[1] * r[1] for r in A)
    det = g11 * g22 - g12 * g12
    inv = [[Fraction(g22, det), Fraction(-g12, det)], [Fraction(-g12, det), Fraction(g11, det)]]
    Ap = [[inv[i][0] * r[0] + inv[i][1] * r[1] for r in A] for i in range(2)]
    X = [sum(Ap[i][j] * b[j] for j in range(3)) for i in range(2)]
    return {"Ap": [[float(x) for x in r] for r in Ap], "X": [float(x) for x in X]}
