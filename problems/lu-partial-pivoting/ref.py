import numpy as np


def solve(A):
    n = A.shape[0]
    U = np.array(A, dtype=np.float64)  # the working matrix: elimination turns it into U
    L = np.eye(n)
    perm = np.arange(n)
    for k in range(n - 1):
        # the row, on or below the diagonal, whose entry in column k is the largest in size
        p = k + int(np.argmax(np.abs(U[k:, k])))
        if p != k:
            U[[k, p]] = U[[p, k]]
            L[[k, p], :k] = L[[p, k], :k]  # the multipliers a row has collected go with it
            perm[[k, p]] = perm[[p, k]]
        l = U[k + 1 :, k] / U[k, k]
        L[k + 1 :, k] = l
        U[k + 1 :, k + 1 :] -= l[:, None] * U[k, k + 1 :]  # every row below the pivot, in one operation
        U[k + 1 :, k] = 0.0
    return np.vstack([perm, L, U])
