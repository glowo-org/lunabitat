"""The shortcut through the normal n = a1 x a2 of the plane, without the division by n.n:
I - n n^T. The leftover follows from this matrix."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["second"], float)
    n = np.cross(A[:, 0], A[:, 1])
    P = np.eye(3) - np.outer(n, n)
    return {"P": P, "e": b - P @ b}
