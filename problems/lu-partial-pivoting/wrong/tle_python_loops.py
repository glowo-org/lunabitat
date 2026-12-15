import numpy as np


def solve(A):
    # the right algorithm, entry by entry: three nested Python loops, about n^3 / 3 passes of the inner one
    n = A.shape[0]
    U = np.array(A, dtype=np.float64)
    L = np.eye(n)
    perm = np.arange(n)
    for k in range(n - 1):
        p = k
        for i in range(k + 1, n):
            if abs(U[i, k]) > abs(U[p, k]):
                p = i
        if p != k:
            for j in range(n):
                U[k, j], U[p, j] = U[p, j], U[k, j]
            for j in range(k):
                L[k, j], L[p, j] = L[p, j], L[k, j]
            perm[k], perm[p] = perm[p], perm[k]
        for i in range(k + 1, n):
            l = U[i, k] / U[k, k]
            L[i, k] = l
            for j in range(k + 1, n):
                U[i, j] -= l * U[k, j]
            U[i, k] = 0.0
    return np.vstack([perm, L, U])
