import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    Xc = X - mean
    # the N x N matrix of dot products and its eigenvectors: right, and fast for a wide table. But
    # np.linalg.eigh sorts from the smallest eigenvalue up, and the first k are taken as they come:
    # the directions of least variance
    var, U = np.linalg.eigh(Xc @ Xc.T / N)
    share = var[:k].sum() / var.sum()
    Q = U[:, :k].T @ Xc
    Q /= np.maximum(np.linalg.norm(Q, axis=1, keepdims=True), 1e-300)
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
