# The smaller of the two measured unit shifts, E(1, 0) or E(0, 1), given as the smallest error: the
# smallest lies along an eigenvector, between the axes. The rest is right.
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
    return {"N": [[a, b], [b, c]], "Emin": min(a, c), "half": [math.sqrt(k / l2), math.sqrt(k / l1)]}
