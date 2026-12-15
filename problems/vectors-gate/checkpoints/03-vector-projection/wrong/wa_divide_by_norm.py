"""Divides by the length of d instead of d . d: the foot slides along the line. The height is kept right."""
import numpy as np


def answer(p):
    V = np.array(p[p["height_from"]], float)
    X, Y = (np.array(p[name], float) for name in p["side"])
    d, w = Y - X, V - X
    foot = X + (w @ d) / (d @ d) * d
    return {"foot": X + (w @ d) / np.sqrt(d @ d) * d, "height": float(np.linalg.norm(V - foot))}
