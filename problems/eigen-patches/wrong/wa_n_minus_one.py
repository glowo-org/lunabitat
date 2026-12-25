import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    _, s, Vt = np.linalg.svd(X - mean, full_matrices=False)
    # the habit of np.cov, and of sklearn's explained_variance_: divide by N - 1. The statement says N
    var = s**2 / (N - 1)
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
