# The half-axes of the ellipse of a cloud of points, whose matrix is a covariance: sqrt(lambda), the
# long one for the larger eigenvalue. For the curve d^T N d = k both are wrong (they would be right
# at the level k = lam1 lam2, which no variant has).
import math


def eigenvalues(a, b, c):
    """The eigenvalues of [[a, b], [b, c]], larger first."""
    root = math.sqrt((a - c) ** 2 + 4 * b * b)
    return (a + c + root) / 2, (a + c - root) / 2


def answer(p):
    a, c = p["E10"], p["E01"]
    b = (p["E11"] - a - c) / 2
    l1, l2 = eigenvalues(a, b, c)
    k = p["k"]
    return {"N": [[a, b], [b, c]], "Emin": l2, "half": [math.sqrt(l1), math.sqrt(l2)]}
