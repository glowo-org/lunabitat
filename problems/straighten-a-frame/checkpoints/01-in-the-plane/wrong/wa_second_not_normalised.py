"""Stops one step early: the rest u2 is typed as q2, without making it a unit vector."""
import numpy as np


def answer(p):
    a1, a2 = np.array(p["plane"]["a1"], float), np.array(p["plane"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    return {"q1": q1, "u2": u2, "q2": u2}
