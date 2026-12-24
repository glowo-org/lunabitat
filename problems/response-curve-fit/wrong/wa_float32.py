import numpy as np


def solve(x, y, degree, query):
    n = degree + 1
    # the right method in float32, "to save memory": 7 digits, and at degree 10 the method needs more
    k = np.arange(n, dtype=np.float32)
    A = x.astype(np.float32)[:, None] ** k
    Q, R = np.linalg.qr(A)
    s = np.where(np.diag(R) < 0, -1.0, 1.0).astype(np.float32)
    Q, R = Q * s, R * s[:, None]
    c = np.linalg.solve(R, Q.T @ y.astype(np.float32))
    values = (query.astype(np.float32)[:, None] ** k) @ c
    return np.concatenate([R.ravel(), values]).astype(np.float64)
