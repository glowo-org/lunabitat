"""Q and R are right. The right-hand side is A^T b, that of the normal equations, in R w = A^T b:
the Q of the factorisation is not used (A^T b = R^T Q^T b, one factor R^T too many), and A^T b is typed for Q^T b."""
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
    return {"Q": Q, "R": R, "c": A.T @ b, "w": _solve(R, A.T @ b)}
