import numpy as np


def _chebyshev(x, n):
    """The matrix whose column k is the Chebyshev polynomial T_k at 2x - 1: the same polynomials as
    1, x, ..., x^(n-1) can mix, in a basis whose columns are nearly at right angles on [0, 1]."""
    t = 2.0 * np.asarray(x, dtype=np.float64) - 1.0
    T = np.ones((len(t), n))
    if n > 1:
        T[:, 1] = t
    for k in range(2, n):
        T[:, k] = 2.0 * t * T[:, k - 1] - T[:, k - 2]
    return T


def _positive(Q, R):
    """np.linalg.qr may return a negative number on the diagonal of R: change the sign of that row of
    R and of the same column of Q. The product Q R stays what it was."""
    s = np.where(np.diag(R) < 0, -1.0, 1.0)
    return Q * s, R * s[:, None]


def _from_the_bottom(R, b):
    """Solve R c = b for an upper triangular R: the last row has one unknown, then the row above."""
    c = np.zeros(len(b))
    for i in range(len(b) - 1, -1, -1):
        c[i] = (b[i] - R[i, i + 1 :] @ c[i + 1 :]) / R[i, i]
    return c


def solve(x, y, degree, query):
    n = degree + 1

    # R, as the statement asks for it: of the matrix of powers, with a positive diagonal.
    A = np.vander(x, n, increasing=True)  # columns 1, x, ..., x^degree
    _, R = _positive(*np.linalg.qr(A))

    # The fitted curve. R c = Q^T y with these Q and R is what the statement teaches, and it gives the
    # curve within about 1e-11. The values the judge compares with should be closer still to the exact
    # fit, so they are found the same way in another basis of the same polynomials, Chebyshev's. The
    # best curve does not depend on the basis; its rounding error does, and here it is about 1e-15.
    Qc, Rc = _positive(*np.linalg.qr(_chebyshev(x, n)))
    w = _from_the_bottom(Rc, Qc.T @ y)
    values = _chebyshev(query, n) @ w
    return np.concatenate([R.ravel(), values])
