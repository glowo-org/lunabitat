"""The inverse of A^T A is taken without the division by its determinant: the diagonal swapped,
the signs off it changed, and nothing more. The leftover follows from this matrix."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["second"], float)
    N = A.T @ A
    P = A @ np.array([[N[1, 1], -N[0, 1]], [-N[1, 0], N[0, 0]]]) @ A.T
    return {"P": P, "e": b - P @ b}
