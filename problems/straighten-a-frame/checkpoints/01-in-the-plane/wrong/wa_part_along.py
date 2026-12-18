"""Keeps the part of a2 along q1 and throws away the rest, instead of the other way round."""
import numpy as np


def answer(p):
    a1, a2 = np.array(p["plane"]["a1"], float), np.array(p["plane"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = (q1 @ a2) * q1
    return {"q1": q1, "u2": u2, "q2": u2 / np.linalg.norm(u2)}
