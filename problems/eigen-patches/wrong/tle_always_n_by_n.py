import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    Xc = X - mean
    # the N x N matrix of dot products of the centred patches, whatever the shape of the table: right at
    # every size, and the fast way when the table is wide. But eigh works about N^3 long, and for 3000
    # patches of 256 pixels the other side is the small one
    var, U = np.linalg.eigh(Xc @ Xc.T / N)
    var, U = np.maximum(var[::-1], 0.0), U[:, ::-1]
    share = var[:k].sum() / var.sum()
    Q = U[:, :k].T @ Xc  # a direction in pixel space for each of the first k eigenvectors
    Q /= np.linalg.norm(Q, axis=1, keepdims=True)
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
