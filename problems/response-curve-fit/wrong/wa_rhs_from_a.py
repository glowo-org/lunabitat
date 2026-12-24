import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    A = np.vander(x, n, increasing=True)
    Q, R = np.linalg.qr(A)
    s = np.where(np.diag(R) < 0, -1.0, 1.0)
    Q, R = Q * s, R * s[:, None]
    # the right-hand side with the columns of A, as in the normal equations, in front of R alone:
    # R c = Q^T y takes dot products with the q's, not with the a's
    c = np.linalg.solve(R, A.T @ y)
    return np.concatenate([R.ravel(), np.vander(query, n, increasing=True) @ c])
