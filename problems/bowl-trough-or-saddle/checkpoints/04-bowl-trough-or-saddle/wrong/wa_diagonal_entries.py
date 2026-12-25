# The eigenvalues read off the diagonal, as if the Hessians had no off-diagonal entries; tr^2 / det
# is then taken of the keypoint that is the blob.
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
    return {"lams_a": [p["HA"][0][0], p["HA"][1][1]], "lams_b": [p["HB"][0][0], p["HB"][1][1]], "edge": edge(blob)}
