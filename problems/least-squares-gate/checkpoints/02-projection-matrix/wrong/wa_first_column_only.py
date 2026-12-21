"""The projection onto the first column alone. The leftover follows from this matrix."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["second"], float)
    a1 = A[:, 0]
    P = np.outer(a1, a1) / (a1 @ a1)
    return {"P": P, "e": b - P @ b}
