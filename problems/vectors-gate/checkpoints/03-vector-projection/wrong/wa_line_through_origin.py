"""Projects the vertex's own coordinates onto the direction of the side, as if the line passed
through the origin: X is never used. The height is kept right."""
import numpy as np


def answer(p):
    V = np.array(p[p["height_from"]], float)
    X, Y = (np.array(p[name], float) for name in p["side"])
    d, w = Y - X, V - X
    foot = X + (w @ d) / (d @ d) * d
    return {"foot": (V @ d) / (d @ d) * d, "height": float(np.linalg.norm(V - foot))}
