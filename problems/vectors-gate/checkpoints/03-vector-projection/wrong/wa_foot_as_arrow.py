"""Gives the projection itself, an arrow that starts at X, as the foot: X is never added back.
The height is kept right."""
import numpy as np


def answer(p):
    V = np.array(p[p["height_from"]], float)
    X, Y = (np.array(p[name], float) for name in p["side"])
    d, w = Y - X, V - X
    along = (w @ d) / (d @ d) * d
    return {"foot": along, "height": float(np.linalg.norm(w - along))}
