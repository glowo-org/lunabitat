"""The two vectors change places: the projection onto the patch b, and what it leaves of a."""
import numpy as np


def answer(p):
    a, b = np.array(p["one"]["a"], float), np.array(p["one"]["b"], float)
    P = np.outer(b, b) / (b @ b)
    return {"P": P, "left": a - P @ a}
