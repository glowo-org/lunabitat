"""A (A^T A) A^T: the middle factor is there, but not inverted."""
import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    P = A @ (A.T @ A) @ A.T
    return {"P": P, "p": P @ b, "e": b - P @ b}
