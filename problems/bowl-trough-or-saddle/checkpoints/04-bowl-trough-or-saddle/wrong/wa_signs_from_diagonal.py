# "Both diagonal entries are positive, so it is a bowl": the shape is judged by the diagonal and not
# by the eigenvalues, and the saddle is taken for the blob. The eigenvalues are right.
import math


def eigenvalues(H):
    """Of the symmetric [[a, b], [b, c]], larger first: the roots of
    lambda^2 - (a + c) lambda + (a c - b^2) = 0."""
    (a, b), (_, c) = H
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    return [(a + c + root) / 2, (a + c - root) / 2]


def edge(H):
    """tr^2 / det, which is (l1 + l2)^2 / (l1 l2)."""
    (a, b), (_, c) = H
    return (a + c) ** 2 / (a * c - b * b)


def answer(p):
    la, lb = eigenvalues(p["HA"]), eigenvalues(p["HB"])
    saddle = p["HA"] if la[0] * la[1] < 0 else p["HB"]   # both its diagonal entries are positive
    return {"lams_a": la, "lams_b": lb, "edge": edge(saddle)}
