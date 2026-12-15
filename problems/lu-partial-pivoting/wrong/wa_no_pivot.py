import numpy as np


def solve(A):
    # elimination as by hand, rows left where they are: a zero pivot divides by zero, a tiny one
    # gives huge multipliers and a product that is not A
    n = A.shape[0]
    U = np.array(A, dtype=np.float64)
    L = np.eye(n)
    perm = np.arange(n)
    with np.errstate(all="ignore"):
        for k in range(n - 1):
            l = U[k + 1 :, k] / U[k, k]
            L[k + 1 :, k] = l
            U[k + 1 :, k + 1 :] -= l[:, None] * U[k, k + 1 :]
            U[k + 1 :, k] = 0.0
    return np.vstack([perm, L, U])
