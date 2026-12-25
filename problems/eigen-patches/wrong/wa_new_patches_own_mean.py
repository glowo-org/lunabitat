import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    _, s, Vt = np.linalg.svd(X - mean, full_matrices=False)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    # the new patches centred as the table was, with their own mean: `Y - Y.mean(axis=0)`. But the
    # components were learnt around the mean patch of X, and a single new patch minus its own mean is zero
    own = Y.mean(axis=0)
    rebuilt = own + ((Y - own) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
