# k multiplied by the eigenvalue under the root instead of divided by it: sqrt(k lambda).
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
    return {"N": [[a, b], [b, c]], "Emin": l2, "half": [math.sqrt(k * l1), math.sqrt(k * l2)]}
