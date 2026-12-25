import math


def eigenvalues(a, b, c):
    """The eigenvalues of [[a, b], [b, c]], larger first."""
    root = math.sqrt((a - c) ** 2 + 4 * b * b)
    return (a + c + root) / 2, (a + c - root) / 2


def answer(p):
    """E(d) = a u^2 + 2b uv + c v^2: the three shifts give a, c and a + 2b + c. Over unit shifts the
    form runs from lam2 to lam1, and the curve E = k has the half-axes sqrt(k / lam2), the long one,
    and sqrt(k / lam1)."""
    a, c = p["E10"], p["E01"]
    b = (p["E11"] - a - c) / 2
    l1, l2 = eigenvalues(a, b, c)
    k = p["k"]
    return {"N": [[a, b], [b, c]], "Emin": l2, "half": [math.sqrt(k / l2), math.sqrt(k / l1)]}
