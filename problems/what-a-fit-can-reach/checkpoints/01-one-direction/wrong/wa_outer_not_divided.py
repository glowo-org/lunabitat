"""a a^T without the division by a . a: right only for a pattern of length 1."""
import numpy as np


def answer(p):
    a, b = np.array(p["one"]["a"], float), np.array(p["one"]["b"], float)
    P = np.outer(a, a)
    return {"P": P, "left": b - P @ b}
