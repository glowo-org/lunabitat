"""A A^T: the middle factor, the inverse of A^T A, is left out. The leftover follows from this matrix."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["second"], float)
    P = A @ A.T
    return {"P": P, "e": b - P @ b}
