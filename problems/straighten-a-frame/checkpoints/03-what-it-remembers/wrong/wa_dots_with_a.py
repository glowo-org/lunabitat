"""The right factor, but the coordinates are dot products of b with a1 and a2, not with q1 and q2."""
import numpy as np


def _factor(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    return a1, a2, np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])


def answer(p):
    a1, a2, T = _factor(p)
    x = np.array(p["space"]["x"], float)
    b = x[0] * a1 + x[1] * a2
    return {"T": T, "y": np.array([a1 @ b, a2 @ b])}
