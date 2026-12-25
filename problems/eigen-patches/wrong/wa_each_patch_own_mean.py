import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    # every patch minus its own mean brightness, a habit from comparing patches: one number per row.
    # Centring takes the mean of every column, the mean patch, and that one is still inside the table
    own = Y.mean(axis=1, keepdims=True)
    _, s, Vt = np.linalg.svd(X - X.mean(axis=1, keepdims=True), full_matrices=False)
    var = s**2 / N
    share = var[:k].sum() / var.sum()
    Q = Vt[:k]
    rebuilt = own + ((Y - own) @ Q.T) @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()
    return np.concatenate([var[:k], [share], rebuilt.ravel(), [error]])
