import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    # np.vander as it comes puts the highest power first: the curve is the same curve, but R is the
    # factor of another matrix, with the columns x^d, ..., x, 1
    A = np.vander(x, n)
    Q, R = np.linalg.qr(A)
    s = np.where(np.diag(R) < 0, -1.0, 1.0)
    Q, R = Q * s, R * s[:, None]
    c = np.linalg.solve(R, Q.T @ y)
    return np.concatenate([R.ravel(), np.vander(query, n) @ c])
