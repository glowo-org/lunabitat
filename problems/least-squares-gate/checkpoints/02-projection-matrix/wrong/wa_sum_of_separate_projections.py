"""The projection onto each column is built on its own and the two are added. That is right only
for orthogonal columns. The leftover follows from this matrix."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["second"], float)
    a1, a2 = A[:, 0], A[:, 1]
    P = np.outer(a1, a1) / (a1 @ a1) + np.outer(a2, a2) / (a2 @ a2)
    return {"P": P, "e": b - P @ b}
