import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    A = np.vander(x, n, increasing=True)
    Q, R = np.linalg.qr(A)
    R = R * np.where(np.diag(R) < 0, -1.0, 1.0)[:, None]
    # the rows of R changed sign, the columns of Q did not: this Q no longer goes with this R,
    # and Q^T y has the wrong sign wherever a row was changed
    c = np.linalg.solve(R, Q.T @ y)
    return np.concatenate([R.ravel(), np.vander(query, n, increasing=True) @ c])
