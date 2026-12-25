import math


def answer(p):
    """The definition of the page, for a matrix with one singular value that is not 0:
    A = sigma u v^T, so A+ = v u^T / sigma. v is the unit vector along the rows, sigma the length
    of A v, u = A v / sigma. The direction that A sends to 0 is v turned by a right angle."""
    A, b = p["S"], p["r"]
    row = max(A, key=lambda r: abs(r[0]) + abs(r[1]))
    size = math.hypot(*row)
    v = [row[0] / size, row[1] / size]
    Av = [r[0] * v[0] + r[1] * v[1] for r in A]
    sigma = math.sqrt(sum(x * x for x in Av))
    u = [x / sigma for x in Av]
    Ap = [[v[i] * u[j] / sigma for j in range(3)] for i in range(2)]
    X = [sum(Ap[i][j] * b[j] for j in range(3)) for i in range(2)]
    return {"Ap": Ap, "X": X, "d": [-v[1], v[0]]}
