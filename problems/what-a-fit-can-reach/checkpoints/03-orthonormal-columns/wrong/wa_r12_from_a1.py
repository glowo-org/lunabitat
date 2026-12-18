"""The entry above the diagonal of R is a1 . a2, taken with a1 instead of the unit vector q1; Q is
right, and w is solved with that R."""
import numpy as np


def _factors(p):
    """Gram-Schmidt on the columns of A, done right: Q, R and Q^T b."""
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    a1, a2 = A[:, 0], A[:, 1]
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    Q = np.column_stack([q1, u2 / np.linalg.norm(u2)])
    R = np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])
    return A, b, Q, R, Q.T @ b


def _solve(R, c):
    """R w = c for an upper triangular R, from the bottom."""
    w2 = c[1] / R[1, 1]
    return [(c[0] - R[0, 1] * w2) / R[0, 0], w2]


def answer(p):
    A, b, Q, R, c = _factors(p)
    R[0, 1] = A[:, 0] @ A[:, 1]
    return {"Q": Q, "R": R, "c": c, "w": _solve(R, c)}
