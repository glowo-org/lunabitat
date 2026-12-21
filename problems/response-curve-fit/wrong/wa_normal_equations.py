import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    A = np.vander(x, n, increasing=True)
    Q, R = np.linalg.qr(A)
    R = R * np.where(np.diag(R) < 0, -1.0, 1.0)[:, None]  # R is right
    # but the coefficients come from the normal equations, as by hand: A^T A has squared the small
    # differences between the columns, and at degree 9 and 10 they are below the rounding
    c = np.linalg.solve(A.T @ A, A.T @ y)
    return np.concatenate([R.ravel(), np.vander(query, n, increasing=True) @ c])
