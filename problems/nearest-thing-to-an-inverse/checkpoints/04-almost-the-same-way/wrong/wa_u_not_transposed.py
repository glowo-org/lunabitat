from fractions import Fraction

SIGMA = (Fraction(5), Fraction(1, 10))


def answer(p):
    """V Sigma+ U b: U is not transposed, so the readings are multiplied with the rows of U and not
    with its columns u_1 and u_2."""
    U = [[Fraction(x, 5) for x in r] for r in p["U5"]]
    V = [[Fraction(x, 5) for x in r] for r in p["V5"]]
    b = [Fraction(str(x)) for x in p["b4"]]
    c = [U[j][0] * b[0] + U[j][1] * b[1] for j in range(2)]
    X = [c[0] / SIGMA[0] * V[i][0] + c[1] / SIGMA[1] * V[i][1] for i in range(2)]
    cut = [c[0] / SIGMA[0] * V[i][0] for i in range(2)]
    return {"X": [float(x) for x in X], "Xcut": [float(x) for x in cut]}
