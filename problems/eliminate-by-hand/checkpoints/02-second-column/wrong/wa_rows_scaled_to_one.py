# Every row divided by its pivot at the end, as in the row echelon form with leading ones: U gets
# a diagonal of ones. The multiplier is right.
from fractions import Fraction


def answer(p):
    U = [[Fraction(v) for v in row] for row in p["M"]]
    l32 = None
    for j in range(3):
        for i in range(j + 1, 3):
            l = U[i][j] / U[j][j]
            U[i] = [v - l * t for v, t in zip(U[i], U[j])]
            l32 = l
    scaled = [[v / U[k][k] for v in U[k]] for k in range(3)]
    return {"l32": float(l32), "U": [[float(v) for v in row] for row in scaled]}
