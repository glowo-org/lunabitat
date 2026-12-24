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
    """The blob is the keypoint whose two eigenvalues have one sign (a bowl, upright or upside
    down); the other has one of each, a saddle. tr^2 / det is asked of the blob."""
    la, lb = eigenvalues(p["HA"]), eigenvalues(p["HB"])
    blob = p["HA"] if la[0] * la[1] > 0 else p["HB"]
    return {"lams_a": la, "lams_b": lb, "edge": edge(blob)}
