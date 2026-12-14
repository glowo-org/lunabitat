"""Gives the length of the projection, from X to the foot, instead of the length of what the
projection leaves, from the foot to the vertex. The foot is right."""
import numpy as np


def answer(p):
    V = np.array(p[p["height_from"]], float)
    X, Y = (np.array(p[name], float) for name in p["side"])
    d, w = Y - X, V - X
    foot = X + (w @ d) / (d @ d) * d
    return {"foot": foot, "height": float(abs(w @ d) / np.sqrt(d @ d))}
