# The eigenvalues without their signs: the sizes are right, but a saddle then looks like a bowl,
# and a bowl upside down like one that stands upright.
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
    blob = p["HA"] if la[0] * la[1] > 0 else p["HB"]
    return {"lams_a": [abs(x) for x in la], "lams_b": [abs(x) for x in lb], "edge": edge(blob)}
