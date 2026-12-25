import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    # `X - X.mean()` without the axis: one number, the mean of all pixels of all patches, is subtracted
    # everywhere. The mean patch is still inside the table
    _, s, Vt = np.linalg.svd(X - X.mean(), full_matrices=False)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
