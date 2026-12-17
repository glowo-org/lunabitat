# The x, y, z of a lamp mixed up with its coordinates in the basis of the three lamps. Forward: the
# entries of the fourth lamp used as the coefficients of the photos. Reverse: the coordinates are
# right, and typed again as the lamp.
from fractions import Fraction


def solve(M, w):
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


def basis_and_goal(p):
    """What the checkpoint solves in and for: the three lamps and the fourth lamp, or the three photos
    and the fourth photo, each photo as a vector of its four pixels."""
    if p["light"] == "forward":
        return p["lamps"], p["target"]
    flat = lambda photo: [photo[0][0], photo[0][1], photo[1][0], photo[1][1]]
    return [flat(P) for P in p["photos"]], flat(p["shot"])


def combine(p, c):
    """The second field for the coordinates c: the photo under the fourth lamp, or the fourth lamp."""
    if p["light"] == "forward":
        return [[float(sum(c[i] * p["photos"][i][r][s] for i in range(3))) for s in range(2)] for r in range(2)]
    return [float(sum(c[i] * p["lamps"][i][k] for i in range(3))) for k in range(3)]


def answer(p):
    if p["light"] == "forward":
        c = [Fraction(v) for v in p["target"]]
        return {"c": [float(v) for v in c], "out": combine(p, c)}
    basis, goal = basis_and_goal(p)
    c = solve([[v[k] for v in basis] for k in range(3)], goal[:3])  # the right coordinates
    return {"c": [float(v) for v in c], "out": [float(v) for v in c]}
