import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    # np.linalg.svd as it comes: full_matrices=True, so Vt has D rows and D columns. All but the first
    # N of its rows belong to variance zero, and making them costs far more than the rest
    _, s, Vt = np.linalg.svd(X - mean)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
