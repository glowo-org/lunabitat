import numpy as np


def solve(X, Y, k):
    N = X.shape[0]
    mean = X.mean(axis=0)
    Xc = X - mean  # float64: every row minus the mean patch

    # The thin SVD of the centred table: Xc = U S Vt with min(N, D) singular values, so no array here
    # is larger than the table itself, tall or wide. The covariance is Xc^T Xc / N = V (S^2 / N) V^T:
    # its eigenvectors are the rows of Vt, already by falling singular value, and its eigenvalues are
    # s^2 / N.
    _, s, Vt = np.linalg.svd(Xc, full_matrices=False)
    variances = s**2 / N
    share = variances[:k].sum() / variances.sum()
    Q = Vt[:k]  # one component per row; their signs do not matter below

    # A new patch: seen from the mean patch of X (not from its own), its k scores, and back.
    scores = (Y - mean) @ Q.T
    rebuilt = mean + scores @ Q
    error = ((Y - rebuilt) ** 2).sum(axis=1).mean()  # squared distances, their mean over the new patches
    return np.concatenate([variances[:k], [share], rebuilt.ravel(), [error]])
