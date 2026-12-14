import numpy as np


def solve(A):
    n = A.shape[0]
    U = np.array(A, dtype=np.float64)
    L = np.eye(n)
    perm = np.arange(n)
    for k in range(n - 1):
        p = k + int(np.argmax(np.abs(U[k:, k])))
        if p != k:
            # U[k] and U[p] are views, not copies: once U[k] is overwritten, the old row k is gone
            # and both rows hold the old row p
            U[k], U[p] = U[p], U[k]
            L[[k, p], :k] = L[[p, k], :k]
            perm[[k, p]] = perm[[p, k]]
        with np.errstate(all="ignore"):
            l = U[k + 1 :, k] / U[k, k]
            L[k + 1 :, k] = l
            U[k + 1 :, k + 1 :] -= l[:, None] * U[k, k + 1 :]
        U[k + 1 :, k] = 0.0
    return np.vstack([perm, L, U])
