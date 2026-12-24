import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    A = np.vander(x, n, increasing=True)
    # np.linalg.qr as it comes: Q R is A and the curve is right, but the diagonal of R has negative
    # numbers (LAPACK's reflections put one in the corner whenever the first column is positive)
    Q, R = np.linalg.qr(A)
    c = np.linalg.solve(R, Q.T @ y)
    return np.concatenate([R.ravel(), np.vander(query, n, increasing=True) @ c])
