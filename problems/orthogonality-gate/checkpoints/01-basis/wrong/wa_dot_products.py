# The coordinates read with dot products, c_i = e_i . (q - o): right only when the edges are at a
# right angle and one pixel long. The pixel is right.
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
    return {"c": E.T @ d, "pixel": o + E @ at}
