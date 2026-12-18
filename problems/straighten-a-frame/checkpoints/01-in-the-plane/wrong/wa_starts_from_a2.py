"""Gram-Schmidt in the other order: keeps the direction of a2 and bends a1."""
import numpy as np


def answer(p):
    a1, a2 = np.array(p["plane"]["a1"], float), np.array(p["plane"]["a2"], float)
    q1 = a2 / np.linalg.norm(a2)
    u2 = a1 - (q1 @ a1) * q1
    return {"q1": q1, "u2": u2, "q2": u2 / np.linalg.norm(u2)}
