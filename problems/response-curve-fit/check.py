import numpy as np

TOL_VALUES = 1e-7  # the fitted curve against the reference, on exposures that run from 0 to 1
TOL_Q = 1e-7       # the columns of A R^-1 against orthonormal ones
TOL_ZERO = 1e-9    # R below its diagonal, relative to its largest entry

# What the tolerances separate, measured on these tests (gen.py) against a fit in 80-bit floats:
#   values  reference 1e-15; R c = Q^T y from Householder 9e-12, from modified Gram-Schmidt 3e-9;
#           the normal equations 2e-7 to 1e-4 at degree 9 and 10, float32 up to 2e-3
#   A R^-1  any R of a QR factorisation 2e-9 (the check's own rounding included);
#           the Cholesky factor of A^T A 2e-4 at degree 9 and up to 4e-2 at degree 10, classical Gram-Schmidt 1
#   accepted on purpose: R of a proper QR with R^T R c = A^T y, no Q at all, is right to 9e-9 in the
#           values. A^T A is never formed there, and that is what the problem is about


def _q_of(A, R):
    """A R^-1, a column at a time: column j of A, less what the earlier columns of Q hold of it by R,
    over R[j, j]. This is Gram-Schmidt run with the numbers of R instead of dot products."""
    Q = np.empty_like(A)
    for j in range(A.shape[1]):
        Q[:, j] = (A[:, j] - Q[:, :j] @ R[:j, j]) / R[j, j]
    return Q


def _check_r(R, x, report, hint):
    n = R.shape[0]
    size = float(np.abs(R).max())
    low = np.tril(np.abs(R), -1)
    if (low > TOL_ZERO * size).any():
        i, j = (int(k) for k in np.argwhere(low > TOL_ZERO * size)[0])
        report.append(f"R[{i}, {j}] = {R[i, j]:.9g}: R must be zero below its diagonal{hint}")
        return
    d = np.diag(R)
    if (d <= 0).any():
        j = int(np.argmax(d <= 0))
        report.append(
            f"R[{j}, {j}] = {d[j]:.9g}: the diagonal of R must be positive. A library's QR may return a negative "
            f"number there: change the sign of that row of R, and of the same column of Q"
        )
        return
    A = np.vander(x, n, increasing=True)
    with np.errstate(all="ignore"):
        Q = _q_of(A, R)
        G = Q.T @ Q
    off = np.abs(G - np.eye(n))
    if not np.isfinite(off).all():
        report.append("R: A R^-1 could not be formed, a number on the diagonal of R is too close to zero")
        return
    if off.max() > TOL_Q:
        i, j = (int(k) for k in np.unravel_index(int(np.argmax(off)), off.shape))
        what = (f"column {j} has squared length {G[j, j]:.9g}, not 1" if i == j
                else f"columns {min(i, j)} and {max(i, j)} have the dot product {G[i, j]:.3g}, not 0")
        if n >= 7 and off.max() < 1.5:
            why = ("An R that passes at low degrees and fails here has lost digits: was it made from A^T A, or from "
                   "dot products with columns that still held the earlier directions?")
        elif off.max() < 1e-3:
            why = "It is right to a few digits only: was something computed in float32?"
        else:
            why = "Is it the factor of the A of the statement, with the columns 1, x, ..., x^d in this order?"
        report.append(
            f"R is not the triangular factor of A: the columns of A R^-1 must be orthonormal, but {what} "
            f"(off by {off.max():.3g}, allowed {TOL_Q:g}). {why}{hint}"
        )


def check(expected, got, args):
    """R is not compared with the reference's: with your R, A R^-1 must have orthonormal columns, which
    only the triangular factor of A does. The fitted values are compared with the reference's."""
    x = np.asarray(args["x"], dtype=np.float64)
    n = int(args["degree"]) + 1
    m = len(args["query"])
    if got.shape != (n * n + m,):
        return False, (f"wrong shape: expected ({n * n + m},), that is the {n * n} entries of R row by row, then the "
                       f"{m} values of the curve; got {got.shape}")
    if got.dtype.kind not in "biuf":
        return False, f"wrong type: expected real numbers, got {got.dtype}"
    hint = f" (your array is {got.dtype}; the statement asks for float64)" if got.dtype != np.float64 else ""
    g = got.astype(np.float64)
    if not np.isfinite(g).all():
        return False, "output contains NaN or infinity"
    R, values = g[: n * n].reshape(n, n), g[n * n :]

    report = []
    _check_r(R, x, report, hint)
    r_ok = not report

    diff = np.abs(values - np.asarray(expected, dtype=np.float64)[n * n :])
    if diff.max() > TOL_VALUES:
        k = int(np.argmax(diff))
        why = (" Your R passed, so look at how the coefficients are found: from R c = Q^T y, with the Q that goes "
               "with this R, and with nothing taken from A^T A?" if r_ok else "")
        report.append(
            f"the curve is off: at query[{k}] = {float(args['query'][k]):.6g} your value is {values[k]:.10g}, the "
            f"reference has {float(expected[n * n + k]):.10g} (largest difference {diff.max():.3g}, allowed "
            f"{TOL_VALUES:g}).{why}{hint}"
        )
    return not report, "; ".join(report)
