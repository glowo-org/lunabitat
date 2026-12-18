"""Divides by the length of a1 once instead of twice: takes (a1 . a2 / ||a1||) a1 away."""
import numpy as np


def answer(p):
    a1, a2 = np.array(p["plane"]["a1"], float), np.array(p["plane"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (a1 @ a2) / np.linalg.norm(a1) * a1
    return {"q1": q1, "u2": u2, "q2": u2 / np.linalg.norm(u2)}
