"""A A^T: the factor (A^T A)^-1 in the middle is left out (right only for orthonormal columns)."""
import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    P = A @ A.T
    return {"P": P, "p": P @ b, "e": b - P @ b}
