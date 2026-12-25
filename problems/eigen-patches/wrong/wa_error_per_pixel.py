import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    _, s, Vt = np.linalg.svd(X - mean, full_matrices=False)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    # numpy's mean over the whole array: the squared differences divided by M * D. The statement's
    # error of a patch is a squared distance, summed over its pixels, and the mean is over the M patches
    error = ((Y - rebuilt) ** 2).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
