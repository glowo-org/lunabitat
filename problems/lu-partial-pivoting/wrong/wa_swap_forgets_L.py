import numpy as np


def solve(A):
    n = A.shape[0]
    U = np.array(A, dtype=np.float64)
    L = np.eye(n)
    perm = np.arange(n)
    for k in range(n - 1):
        p = k + int(np.argmax(np.abs(U[k:, k])))
        if p != k:
            U[[k, p]] = U[[p, k]]
            perm[[k, p]] = perm[[p, k]]
            # the multipliers the two rows already have in L stay where they were
        l = U[k + 1 :, k] / U[k, k]
        L[k + 1 :, k] = l
        U[k + 1 :, k + 1 :] -= l[:, None] * U[k, k + 1 :]
        U[k + 1 :, k] = 0.0
    return np.vstack([perm, L, U])
