"""Makes the right angle but never the length 1: q1 = a1 and q2 = u2."""
import numpy as np


def answer(p):
    a1, a2 = np.array(p["plane"]["a1"], float), np.array(p["plane"]["a2"], float)
    u2 = a2 - (a1 @ a2) / (a1 @ a1) * a1
    return {"q1": a1, "u2": u2, "q2": u2}
