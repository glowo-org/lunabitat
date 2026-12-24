import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    A = np.vander(x, n, increasing=True)
    Q, R = np.linalg.qr(A)
    R = R * np.where(np.diag(R) < 0, -1.0, 1.0)[:, None]  # R is right
    # the natural repair of the normal equations: every column divided by its length first. That cures
    # columns of very different sizes, but nearly parallel columns stay nearly parallel, and A^T A
    # still squares what little separates them
    size = np.linalg.norm(A, axis=0)
    B = A / size
    c = np.linalg.solve(B.T @ B, B.T @ y) / size
    return np.concatenate([R.ravel(), np.vander(query, n, increasing=True) @ c])
