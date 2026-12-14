"""Projects the side onto the arrow to the vertex instead of that arrow onto the side: a point of
the line through X and the vertex. The height is kept right."""
import numpy as np


def answer(p):
    V = np.array(p[p["height_from"]], float)
    X, Y = (np.array(p[name], float) for name in p["side"])
    d, w = Y - X, V - X
    foot = X + (w @ d) / (d @ d) * d
    return {"foot": X + (w @ d) / (w @ w) * w, "height": float(np.linalg.norm(V - foot))}
