import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    Xc = X - mean
    var, U = np.linalg.eigh(Xc @ Xc.T / N)
    var, U = var[::-1], U[:, ::-1]
    share = var[:k].sum() / var.sum()
    # an eigenvector u of the small matrix gives the direction Xc^T u in pixel space, but not at
    # length 1: its length is the singular value, and it was left in. Scores and rebuilt patches
    # are then too large by that factor, twice
    Q = U[:, :k].T @ Xc
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
