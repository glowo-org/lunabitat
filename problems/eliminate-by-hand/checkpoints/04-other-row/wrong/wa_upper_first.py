# The two triangular systems solved in the wrong order: U z = y' first, then L w = z, which
# solves U L w = y' and not L U w = y'. L is right.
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
    z = back(U, [Fraction(v) for v in p["ys"]])
    return {"L": floats(L), "z": floats(z), "def": floats(forward(L, z))}
