"""The columns of Q are a1 and what is left of a2: orthogonal, but not cut to length 1. The factor that
goes with them has ones on its diagonal, and w is solved from R w = Q^T b as if Q^T Q were I."""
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
    A, b, _, _, _ = _factors(p)
    a1, a2 = A[:, 0], A[:, 1]
    share = (a1 @ a2) / (a1 @ a1)
    Q = np.column_stack([a1, a2 - share * a1])
    R = np.array([[1, share], [0, 1]])
    return {"Q": Q, "R": R, "c": Q.T @ b, "w": _solve(R, Q.T @ b)}
