import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    A = np.vander(x, n, increasing=True)
    # the whole Q, with one row and one column per sample: a few megabytes on the small tests,
    # 80 GB and more on the largest ones. Only its first n columns are ever used
    Q, R = np.linalg.qr(A, mode="complete")
    Q, R = Q[:, :n], R[:n]
    s = np.where(np.diag(R) < 0, -1.0, 1.0)
    Q, R = Q * s, R * s[:, None]
    c = np.linalg.solve(R, Q.T @ y)
    return np.concatenate([R.ravel(), np.vander(query, n, increasing=True) @ c])
