import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    U, s, Vt = np.linalg.svd(X - mean, full_matrices=False)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    # the wrong side of the factorisation: the columns of U have one number per patch of X (they hold
    # its scores, scaled). The directions in pixel space are the rows of Vt. A new patch has D numbers,
    # a column of U has N: the product below does not exist unless N = D
    Q = U[:, :k].T
    rebuilt = mean + ((Y - mean) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
