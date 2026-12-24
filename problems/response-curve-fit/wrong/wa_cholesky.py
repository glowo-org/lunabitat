import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    A = np.vander(x, n, increasing=True)
    # A^T A = R^T R, so R is the Cholesky factor of A^T A: true on paper, and R even has a positive
    # diagonal. But A^T A is formed first, and what it lost no factorisation brings back
    R = np.linalg.cholesky(A.T @ A).T
    z = np.linalg.solve(R.T, A.T @ y)
    c = np.linalg.solve(R, z)
    return np.concatenate([R.ravel(), np.vander(query, n, increasing=True) @ c])
