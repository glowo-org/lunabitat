# The plane that passes through the first three samples exactly, as in count-the-solutions: three
# equations, three unknowns, the other samples not used. The disparity at Q is the one of that plane.
from fractions import Fraction


def solve(M, r):
    n = len(M)
    M = [[Fraction(v) for v in row] + [Fraction(t)] for row, t in zip(M, r)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if M[i][k] != 0)
        M[k], M[pivot] = M[pivot], M[k]
        for i in range(k + 1, n):
            l = M[i][k] / M[k][k]
            M[i] = [x - l * y for x, y in zip(M[i], M[k])]
    x = [Fraction(0)] * n
    for k in reversed(range(n)):
        x[k] = (M[k][n] - sum(M[k][j] * x[j] for j in range(k + 1, n))) / M[k][k]
    return x


def answer(p):
    u, v, h = solve([[x, y, 1] for x, y in p["pix"][:3]], p["dis"][:3])
    qx, qy = p["Q"]
    return {"plane": [float(u), float(v), float(h)], "d": float(u * qx + v * qy + h)}
