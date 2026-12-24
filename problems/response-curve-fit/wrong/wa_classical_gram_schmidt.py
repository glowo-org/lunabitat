import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    A = np.vander(x, n, increasing=True)
    Q = np.empty_like(A)
    R = np.zeros((n, n))
    for j in range(n):
        # Gram-Schmidt as the formula reads: every dot product is taken with the column a_j itself.
        # With rounding, the q's are not exactly at right angles, and nothing here corrects that:
        # at degree 9 and 10 the last columns of Q are far from orthogonal to the first ones
        R[:j, j] = Q[:, :j].T @ A[:, j]
        u = A[:, j] - Q[:, :j] @ R[:j, j]
        R[j, j] = np.sqrt(u @ u)
        Q[:, j] = u / R[j, j]
    c = np.linalg.solve(R, Q.T @ y)
    return np.concatenate([R.ravel(), np.vander(query, n, increasing=True) @ c])
