from fractions import Fraction


def answer(p):
    """The first row clears column 1 below it: l_i1 is the entry of row i in column 1 over the
    pivot, and row i becomes row i - l_i1 row 1, in all its entries."""
    M = [[Fraction(v) for v in row] for row in p["M"]]
    l21, l31 = M[1][0] / M[0][0], M[2][0] / M[0][0]
    M1 = [M[0],
          [v - l21 * t for v, t in zip(M[1], M[0])],
          [v - l31 * t for v, t in zip(M[2], M[0])]]
    return {"l21": float(l21), "l31": float(l31), "M1": [[float(v) for v in row] for row in M1]}
