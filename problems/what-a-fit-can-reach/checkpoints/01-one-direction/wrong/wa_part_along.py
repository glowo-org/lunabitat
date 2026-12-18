"""P is right, but the part along a, P b, is typed where the leftover b - P b is asked."""
import numpy as np


def answer(p):
    a, b = np.array(p["one"]["a"], float), np.array(p["one"]["b"], float)
    P = np.outer(a, a) / (a @ a)
    return {"P": P, "left": P @ b}
