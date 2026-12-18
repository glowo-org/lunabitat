"""The whole-number matrix of the inverse of A^T A is used, and the division by its determinant is
forgotten at the end: A adj(A^T A) A^T."""
import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    N = A.T @ A
    adj = np.array([[N[1, 1], -N[0, 1]], [-N[1, 0], N[0, 0]]])
    P = A @ adj @ A.T
    return {"P": P, "p": P @ b, "e": b - P @ b}
