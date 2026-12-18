"""The second diagonal entry is the length of a2 itself, not of what is left of it."""
import numpy as np


def _factor(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    return a1, a2, np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])


def answer(p):
    a1, a2, T = _factor(p)
    T[1, 1] = np.linalg.norm(a2)
    return {"T": T, "y": T @ np.array(p["space"]["x"], float)}
