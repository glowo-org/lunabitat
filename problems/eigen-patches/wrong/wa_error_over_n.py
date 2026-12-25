import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    _, s, Vt = np.linalg.svd(X - mean, full_matrices=False)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    # divided by N, the count of everything else on the page: there are M new patches, not N
    error = ((Y - rebuilt) ** 2).sum() / N
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
