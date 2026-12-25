# The half-axes measured along the axes u and v: sqrt(k / a) and sqrt(k / c), where the curve crosses
# them. Its longest and shortest reach lie along the eigenvectors.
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
    along = sorted((math.sqrt(k / a), math.sqrt(k / c)), reverse=True)
    return {"N": [[a, b], [b, c]], "Emin": l2, "half": along}
