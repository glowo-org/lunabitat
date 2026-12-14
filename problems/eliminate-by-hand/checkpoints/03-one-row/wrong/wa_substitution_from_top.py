# z is right, but the substitution starts at the top row and works down, as for a system whose
# first equation has one unknown: w_i = (z_i - what stands left of the pivot) / u_ii. Left of the
# pivots U has only zeros, so each unknown is its z over its pivot and b, c never reach the rows above.
from fractions import Fraction


def answer(p):
    U = [[Fraction(v) for v in row] for row in p["M"]]
    z = [Fraction(v) for v in p["xs"]]
    for j in range(3):
        for i in range(j + 1, 3):
            l = U[i][j] / U[j][j]
            U[i] = [v - l * t for v, t in zip(U[i], U[j])]
            z[i] -= l * z[j]
    w = [Fraction(0)] * 3
    for i in (0, 1, 2):
        w[i] = (z[i] - sum(U[i][k] * w[k] for k in range(i))) / U[i][i]
    return {"z": [float(v) for v in z], "abc": [float(v) for v in w]}
