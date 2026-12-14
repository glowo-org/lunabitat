import numpy as np


def answer(p):
    """The side as an arrow d from one of its ends X, the vertex as the arrow w from X: the
    projection of w onto d leads from X to the foot, and the rest of w is the height."""
    V = np.array(p[p["height_from"]], float)
    X, Y = (np.array(p[name], float) for name in p["side"])
    d, w = Y - X, V - X
    foot = X + (w @ d) / (d @ d) * d
    return {"foot": foot, "height": float(np.linalg.norm(V - foot))}
