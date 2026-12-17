from fractions import Fraction


def solve(M, w):
    """The solution of M x = w (three equations, three unknowns) by elimination, in fractions."""
    A = [[Fraction(v) for v in row] + [Fraction(b)] for row, b in zip(M, w)]
    for k in range(3):
        i = next(i for i in range(k, 3) if A[i][k] != 0)
        A[k], A[i] = A[i], A[k]
        for i in range(k + 1, 3):
            l = A[i][k] / A[k][k]
            A[i] = [x - l * y for x, y in zip(A[i], A[k])]
    x = [Fraction(0)] * 3
    for k in (2, 1, 0):
        x[k] = (A[k][3] - sum(A[k][j] * x[j] for j in range(k + 1, 3))) / A[k][k]
    return x


def answer(p):
    lamps, photos = p["lamps"], p["photos"]
    if p["light"] == "forward":
        # the lamps are the columns of L, and L c = l
        L = [[lamp[r] for lamp in lamps] for r in range(3)]
        c = solve(L, p["target"])
        # the photo is the same combination of the three photos, pixel by pixel
        out = [[float(sum(c[i] * photos[i][r][s] for i in range(3))) for s in range(2)] for r in range(2)]
    else:
        # one equation per pixel, c1 P1 + c2 P2 + c3 P3 = P there: the first three pixels fix c
        pixels = [(0, 0), (0, 1), (1, 0)]
        K = [[photos[i][r][s] for i in range(3)] for r, s in pixels]
        c = solve(K, [p["shot"][r][s] for r, s in pixels])
        # the lamp is the same combination of the three lamps
        out = [float(sum(c[i] * lamps[i][k] for i in range(3))) for k in range(3)]
    return {"c": [float(v) for v in c], "out": out}
