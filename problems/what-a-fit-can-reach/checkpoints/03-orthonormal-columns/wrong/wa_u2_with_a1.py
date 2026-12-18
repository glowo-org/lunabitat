"""Gram-Schmidt takes its share of a2 along a1, not along the unit vector q1: u2 = a2 - (q1 . a2) a1.
That u2 is not orthogonal to q1; it is cut to length 1 all the same, and the rest follows from it."""
import numpy as np


def _solve(R, c):
    """R w = c for an upper triangular R, from the bottom."""
    w2 = c[1] / R[1, 1]
    return [(c[0] - R[0, 1] * w2) / R[0, 0], w2]


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    a1, a2 = A[:, 0], A[:, 1]
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * a1
    Q = np.column_stack([q1, u2 / np.linalg.norm(u2)])
    R = np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])
    c = Q.T @ b
    return {"Q": Q, "R": R, "c": c, "w": _solve(R, c)}
