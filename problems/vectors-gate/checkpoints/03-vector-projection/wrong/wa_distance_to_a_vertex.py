"""Measures from the vertex to an end of the side, X, instead of to the foot. The foot is right."""
import numpy as np


def answer(p):
    V = np.array(p[p["height_from"]], float)
    X, Y = (np.array(p[name], float) for name in p["side"])
    d, w = Y - X, V - X
    foot = X + (w @ d) / (d @ d) * d
    return {"foot": foot, "height": float(np.linalg.norm(w))}
