# L written with -l below its diagonal: the sign of the row operations ("minus l times a row")
# instead of the multipliers themselves, so that L U is no longer M. z and the row of the map are
# right (found by carrying y' through the row operations).
from fractions import Fraction


def lu(M):
    U = [[Fraction(v) for v in row] for row in M]
    L = [[Fraction(int(i == j)) for j in range(3)] for i in range(3)]
    for j in range(3):
        for i in range(j + 1, 3):
            L[i][j] = U[i][j] / U[j][j]
            U[i] = [v - L[i][j] * t for v, t in zip(U[i], U[j])]
    return L, U


def forward(L, b):
    z = []
    for i in range(3):
        z.append((b[i] - sum(L[i][k] * z[k] for k in range(i))) / L[i][i])
    return z


def back(U, z):
    w = [Fraction(0)] * 3
    for i in (2, 1, 0):
        w[i] = (z[i] - sum(U[i][k] * w[k] for k in range(i + 1, 3))) / U[i][i]
    return w


def floats(v):
    return [floats(x) for x in v] if isinstance(v, list) else float(v)


def answer(p):
    L, U = lu(p["M"])
    z = forward(L, p["ys"])
    flipped = [[-L[i][j] if i > j else L[i][j] for j in range(3)] for i in range(3)]
    return {"L": floats(flipped), "z": floats(z), "def": floats(back(U, z))}
