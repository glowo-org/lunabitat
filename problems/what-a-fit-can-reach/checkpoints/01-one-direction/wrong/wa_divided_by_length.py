"""a a^T divided by the length of a, not by its square a . a."""
import numpy as np


def answer(p):
    a, b = np.array(p["one"]["a"], float), np.array(p["one"]["b"], float)
    P = np.outer(a, a) / np.linalg.norm(a)
    return {"P": P, "left": b - P @ b}
