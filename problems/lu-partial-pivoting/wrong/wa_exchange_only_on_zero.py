import numpy as np


def solve(A):
    # exchanges rows only when the pivot is exactly zero, with the first row below that has a
    # non-zero entry: the division works, but multipliers exceed 1 and a tiny pivot is kept
    n = A.shape[0]
    U = np.array(A, dtype=np.float64)
    L = np.eye(n)
    perm = np.arange(n)
    for k in range(n - 1):
        p = k if U[k, k] != 0 else k + int(np.argmax(U[k:, k] != 0))
        if p != k:
            U[[k, p]] = U[[p, k]]
            L[[k, p], :k] = L[[p, k], :k]
            perm[[k, p]] = perm[[p, k]]
        l = U[k + 1 :, k] / U[k, k]
        L[k + 1 :, k] = l
        U[k + 1 :, k + 1 :] -= l[:, None] * U[k, k + 1 :]
        U[k + 1 :, k] = 0.0
    return np.vstack([perm, L, U])
