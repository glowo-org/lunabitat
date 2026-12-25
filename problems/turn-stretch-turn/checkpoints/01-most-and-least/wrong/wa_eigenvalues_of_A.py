import math


def answer(p):
    """The slip: the sizes of the eigenvalues of A itself for its singular values (when A has no real
    eigenvalue, both have the size sqrt(det A))."""
    (a, b), (c, d) = p["A"]
    G = [[a * a + c * c, a * b + c * d], [a * b + c * d, b * b + d * d]]
    trace, det = a + d, a * d - b * c
    disc = trace * trace - 4 * det
    if disc < 0:
        sizes = [math.sqrt(abs(det))] * 2
    else:
        sizes = sorted((abs((trace + math.sqrt(disc)) / 2), abs((trace - math.sqrt(disc)) / 2)), reverse=True)
    return {"G": G, "sigmas": sizes}
