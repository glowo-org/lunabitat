import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    # the mean is used for the new patches, but never subtracted from the table: these are the
    # directions of the raw patches. The first one points from black at the mean patch, and the
    # "variances" are mean squares
    _, s, Vt = np.linalg.svd(X.astype(np.float64), full_matrices=False)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
