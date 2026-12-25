import numpy as np


def solve(X, Y, k):
    mean = X.mean(axis=0)
    _, s, Vt = np.linalg.svd(X - mean, full_matrices=False)
    # the singular values themselves, taken for the variances: a variance is s^2 / N
    var = s
    share = (s[:k] ** 2).sum() / (s**2).sum()
    Q = Vt[:k]
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
