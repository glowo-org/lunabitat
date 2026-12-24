import numpy as np


def solve(x, y, degree, query):
    # the right method (Gram-Schmidt, each direction taken off what is left of the column), but
    # sample by sample in Python: about n^2 passes over the samples, every pass a Python loop
    n = degree + 1
    N = len(x)
    A = np.vander(x, n, increasing=True)
    Q = np.zeros((N, n))
    R = np.zeros((n, n))
    for j in range(n):
        u = A[:, j].copy()
        for i in range(j):
            r = 0.0
            for t in range(N):
                r += Q[t, i] * u[t]
            R[i, j] = r
            for t in range(N):
                u[t] -= r * Q[t, i]
        norm = 0.0
        for t in range(N):
            norm += u[t] * u[t]
        R[j, j] = np.sqrt(norm)
        for t in range(N):
            Q[t, j] = u[t] / R[j, j]
    b = np.zeros(n)
    for i in range(n):
        for t in range(N):
            b[i] += Q[t, i] * y[t]
    c = np.zeros(n)
    for i in range(n - 1, -1, -1):
        c[i] = (b[i] - R[i, i + 1 :] @ c[i + 1 :]) / R[i, i]
    return np.concatenate([R.ravel(), np.vander(query, n, increasing=True) @ c])
