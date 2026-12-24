# A corner taken for an edge, or an edge for a corner. Given three corners: the pixels p1 and p2 are
# used as the edges, and p0 is never taken away from them. Given the edges: they are read as corner
# pixels, and o is taken away from them once more.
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
    S = E + o[:, None] if p["given"] == "corners" else E - o[:, None]
    return {"c": np.linalg.solve(S, d), "pixel": o + S @ at}
