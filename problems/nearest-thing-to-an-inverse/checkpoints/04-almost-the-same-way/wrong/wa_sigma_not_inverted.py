from fractions import Fraction

SIGMA = (Fraction(5), Fraction(1, 10))


def answer(p):
    """V Sigma U^T b: U and V are swapped, but the readings are multiplied by the singular values
    and not divided. The cut answer then drops the small one."""
    U = [[Fraction(x, 5) for x in r] for r in p["U5"]]
    V = [[Fraction(x, 5) for x in r] for r in p["V5"]]
    b = [Fraction(str(x)) for x in p["b4"]]
    c = [U[0][j] * b[0] + U[1][j] * b[1] for j in range(2)]
    X = [c[0] * SIGMA[0] * V[i][0] + c[1] * SIGMA[1] * V[i][1] for i in range(2)]
    cut = [c[0] * SIGMA[0] * V[i][0] for i in range(2)]
    return {"X": [float(x) for x in X], "Xcut": [float(x) for x in cut]}
