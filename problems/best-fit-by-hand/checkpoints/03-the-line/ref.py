from fractions import Fraction


def normal_equations(A, b):
    """A^T A and A^T b."""
    n = len(A[0])
    N = [[sum(Fraction(row[i]) * row[j] for row in A) for j in range(n)] for i in range(n)]
    r = [sum(Fraction(row[i]) * y for row, y in zip(A, b)) for i in range(n)]
    return N, r


def solve(N, r):
    """Elimination, then back substitution (A^T A needs no row exchange when the columns of A are independent)."""
    n = len(N)
    M = [row[:] + [t] for row, t in zip(N, r)]
    for k in range(n):
        for i in range(k + 1, n):
            l = M[i][k] / M[k][k]
            M[i] = [x - l * y for x, y in zip(M[i], M[k])]
    x = [Fraction(0)] * n
    for k in reversed(range(n)):
        x[k] = (M[k][n] - sum(M[k][j] * x[j] for j in range(k + 1, n))) / M[k][k]
    return x


def answer(p):
    xs, ys = p["xs"], p["ys"]
    m, q = solve(*normal_equations([[x, 1] for x in xs], ys))
    left = [y - (m * x + q) for x, y in zip(xs, ys)]  # measured minus fitted, straight down the column
    return {"line": [float(m), float(q)], "sse": float(sum(e * e for e in left))}
