"""The second column of Q is a2 cut to length 1, with nothing taken away: it is not orthogonal to q1.
The corner of R holds the length of a2."""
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
    A, b, Q, R, _ = _factors(p)
    a2 = A[:, 1]
    Q = np.column_stack([Q[:, 0], a2 / np.linalg.norm(a2)])
    R = np.array([[R[0, 0], R[0, 1]], [0, np.linalg.norm(a2)]])
    return {"Q": Q, "R": R, "c": Q.T @ b, "w": _solve(R, Q.T @ b)}
