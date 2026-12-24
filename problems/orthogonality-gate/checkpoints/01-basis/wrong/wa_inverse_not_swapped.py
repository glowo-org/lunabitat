# c = E^-1 (q - o) with a wrong inverse: for E = [[a, b], [c, d]] the matrix [[a, -b], [-c, d]] / det,
# where the two entries of the diagonal must change places. The pixel is right.
import numpy as np


def givens(p):
    """The origin o, the edges as the columns of E, the offset q - o and the marker point."""
    if p["given"] == "corners":
        o, p1, p2 = (np.array(c, float) for c in p["corners"])
        e1, e2 = p1 - o, p2 - o
    else:
        o, e1, e2 = (np.array(p[k], float) for k in ("o", "e1", "e2"))
    return o, np.column_stack([e1, e2]), np.array(p["q"], float) - o, np.array(p["at"], float)


def answer(p):
    o, E, d, at = givens(p)
    (a, b), (c, e) = E
    return {"c": np.array([[a, -b], [-c, e]]) @ d / (a * e - b * c), "pixel": o + E @ at}
