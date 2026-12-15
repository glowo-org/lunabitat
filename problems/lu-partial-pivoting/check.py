import numpy as np

TOL = 1e-9  # for L as it is; for U and the product, relative to the largest |entry| of A


def _at(mask):
    return tuple(int(i) for i in np.argwhere(mask)[0])


def check(expected, got, args):
    """Any LU factorisation with partial pivoting passes, not only the reference's: when two entries
    of a column are equally large, either may be the pivot. So `expected` is not looked at."""
    a = np.asarray(args["A"], dtype=np.float64)
    n = a.shape[0]
    if got.shape != (2 * n + 1, n):
        return False, f"wrong shape: expected ({2 * n + 1}, {n}), that is perm, the {n} rows of L, then the {n} rows of U; got {got.shape}"
    if got.dtype.kind not in "biuf":
        return False, f"wrong type: expected real numbers, got {got.dtype}"
    hint = f" (your array is {got.dtype}; the statement asks for float64)" if got.dtype != np.float64 else ""
    g = got.astype(np.float64)
    if not np.isfinite(g).all():
        return False, "output contains NaN or infinity: was something divided by a pivot of zero?"
    row, l, u = g[0], g[1 : n + 1], g[n + 1 :]

    if np.any(row != np.round(row)) or sorted(row.tolist()) != list(range(n)):
        shown = np.array2string(row[:12], precision=4, separator=", ") + (" …" if n > 12 else "")
        return False, f"perm must hold each of 0, …, {n - 1} exactly once; yours starts {shown}"
    perm = row.astype(np.int64)
    scale = float(np.abs(a).max())

    bad = np.abs(np.diag(l) - 1.0) > TOL
    if bad.any():
        (i,) = _at(bad)
        return False, f"L[{i}, {i}] = {l[i, i]:.9g}: the diagonal of L must be 1"
    bad = np.triu(np.abs(l), 1) > TOL
    if bad.any():
        i, j = _at(bad)
        return False, f"L[{i}, {j}] = {l[i, j]:.9g}: L must be zero above its diagonal"
    bad = np.tril(np.abs(u), -1) > TOL * scale
    if bad.any():
        i, j = _at(bad)
        return False, f"U[{i}, {j}] = {u[i, j]:.9g}: U must be zero below its diagonal{hint}"

    report = []
    bad = np.abs(l) > 1.0 + TOL
    if bad.any():
        i, j = _at(bad)
        report.append(
            f"L[{i}, {j}] = {l[i, j]:.9g}: a multiplier larger than 1 in size, so the pivot of column {j} was not the "
            f"largest entry in size on or below the diagonal (multipliers that large: {int(bad.sum())})"
        )
    lu = l @ u
    diff = np.abs(a[perm] - lu)
    bad = diff > TOL * scale
    if bad.any():
        i, j = _at(bad)
        report.append(
            f"A[perm] is not L @ U: at [{i}, {j}], A[perm] has {a[perm][i, j]:.9g} and L @ U has {lu[i, j]:.9g} "
            f"(largest difference {diff.max():.3g}, allowed {TOL * scale:.3g}){hint}"
        )
    return not report, "; ".join(report)
