import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    Xc = X - mean
    # PCA as it is defined, and as it is done by hand: the covariance matrix, then its eigenvectors.
    # Right at every size, but C has D rows and D columns, and eigh works about D^3 long: with 4096
    # pixels that is several seconds, for 16 vectors out of 4096
    C = Xc.T @ Xc / N
    var, V = np.linalg.eigh(C)
    var, V = var[::-1], V[:, ::-1]
    share = var[:k].sum() / var.sum()
    Q = V[:, :k].T
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
