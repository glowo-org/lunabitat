"""The factor of the other direction: the matrix that makes Q out of A, the inverse of T."""
import numpy as np


def _factor(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    return a1, a2, np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])


def answer(p):
    _, _, T = _factor(p)
    T = np.linalg.inv(T)
    return {"T": T, "y": T @ np.array(p["space"]["x"], float)}
