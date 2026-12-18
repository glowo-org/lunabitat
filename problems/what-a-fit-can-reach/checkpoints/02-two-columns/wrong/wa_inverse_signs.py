"""The inverse of the 2x2 matrix A^T A with the signs off its diagonal left alone: the diagonal entries
swap places, but the entries off it are not negated. The rest is done right with that matrix."""
import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    N = A.T @ A
    det = N[0, 0] * N[1, 1] - N[0, 1] * N[1, 0]
    inverse = np.array([[N[1, 1], N[0, 1]], [N[1, 0], N[0, 0]]]) / det
    P = A @ inverse @ A.T
    return {"P": P, "p": P @ b, "e": b - P @ b}
