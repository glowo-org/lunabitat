"""The leftover with the subtraction turned round: P b - b."""
import numpy as np


def answer(p):
    a, b = np.array(p["one"]["a"], float), np.array(p["one"]["b"], float)
    P = np.outer(a, a) / (a @ a)
    return {"P": P, "left": P @ b - b}
