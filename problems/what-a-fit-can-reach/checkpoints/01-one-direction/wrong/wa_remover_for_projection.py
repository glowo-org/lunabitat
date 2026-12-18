"""I - P, the matrix that removes the pattern, typed for P; the leftover itself is right."""
import numpy as np


def answer(p):
    a, b = np.array(p["one"]["a"], float), np.array(p["one"]["b"], float)
    P = np.outer(a, a) / (a @ a)
    return {"P": np.eye(3) - P, "left": b - P @ b}
