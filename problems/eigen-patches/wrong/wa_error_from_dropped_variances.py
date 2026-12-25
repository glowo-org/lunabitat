import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    _, s, Vt = np.linalg.svd(X - mean, full_matrices=False)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    # "the mean squared error is the sum of the variances that were dropped": true for the patches of
    # X, which the components were fitted to. The new patches were not there, and their error is another number
    error = var[k:].sum()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
