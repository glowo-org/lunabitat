from fractions import Fraction


def answer(p):
    """The habit of elimination: z is free, so it is set to 0 and the two equations are solved for
    x and y. That point is drawn at the pixel, but it is not the nearest to the origin; its matrix
    [inverse of the first two columns; 0 0] also gives P M = I, and is not P+."""
    P, pix = p["P"], p["pix"]
    a, b, c, d = P[0][0], P[0][1], P[1][0], P[1][1]
    det = a * d - b * c
    inv = [[Fraction(d, det), Fraction(-b, det)], [Fraction(-c, det), Fraction(a, det)]]
    X = [inv[i][0] * pix[0] + inv[i][1] * pix[1] for i in range(2)]
    return {"Pp": [[float(x) for x in inv[0]], [float(x) for x in inv[1]], [0.0, 0.0]],
            "X": [float(X[0]), float(X[1]), 0.0]}
