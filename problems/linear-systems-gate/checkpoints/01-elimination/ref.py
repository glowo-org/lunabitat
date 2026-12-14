from fractions import Fraction


def lu(K):
    """K = L U by elimination without row exchanges or rescaling: column by column, row i minus
    l_ij times row j for every row i below row j. L keeps each multiplier l_ij as it was
    subtracted, in row i and column j, under a diagonal of ones; U is what the elimination ends with."""
    n = len(K)
    U = [[Fraction(v) for v in row] for row in K]
    L = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for j in range(n):
        for i in range(j + 1, n):
            L[i][j] = U[i][j] / U[j][j]      # the entry to clear over the pivot, as the matrix stands now
            U[i] = [v - L[i][j] * t for v, t in zip(U[i], U[j])]
    return L, U


def forward(L, h):
    """The right-hand side through the same row operations: L z = h, from the first row down."""
    z = []
    for i in range(len(L)):
        z.append(h[i] - sum(L[i][k] * z[k] for k in range(i)))
    return z


def back(U, z):
    """U r = z from the last row up: each row has one unknown left once those below it are known."""
    n = len(U)
    r = [Fraction(0)] * n
    for i in reversed(range(n)):
        r[i] = (z[i] - sum(U[i][k] * r[k] for k in range(i + 1, n))) / U[i][i]
    return r


def matches(p):
    """K, with the rows (x_i, y_i, 1), and the right-hand side that the page asks about: the x'
    of the three landing points for the first row of the warp, their y' for the second."""
    K = [[x, y, 1] for x, y in p["src"]]
    col = 0 if p["which"] == "x" else 1
    return K, [Fraction(q[col]) for q in p["dst"]]


def answer(p):
    K, h = matches(p)
    L, U = lu(K)
    row = back(U, forward(L, h))
    return {"L": [[float(v) for v in r] for r in L], "row": [float(v) for v in row]}
