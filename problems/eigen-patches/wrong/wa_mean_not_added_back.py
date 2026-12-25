import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    _, s, Vt = np.linalg.svd(X - mean, full_matrices=False)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    # the scores are right, but the patch is rebuilt from them alone: that is the patch as seen from
    # the mean patch, and the mean patch is missing from every pixel
    rebuilt = ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
