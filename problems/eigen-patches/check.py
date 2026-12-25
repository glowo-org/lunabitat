import numpy as np

TOL = 1e-6  # every number against the reference: |yours - v| <= TOL * max(1, |v|)

# What the tolerance separates, measured on these tests (gen.py) against the reference, a thin SVD in
# float64, every difference relative to max(1, |v|):
#   other right ways in float64 (the N x N matrix of dot products of the centred patches with its
#       eigenvectors turned into components; the covariance matrix with its eigenvectors, where it is fast
#       enough): variances within 2e-14, rebuilt patches within 1e-11, the error within 5e-15
#   the error as Pythagoras gives it, squared length minus squared scores: within 5e-12
#   float32: variances within 2e-7, but rebuilt patches off by 1e-5 where the reference is 0 (k = D) and by
#       5e-6 to 6e-5 on the tests with 600 patches of 2304 and 4096 pixels: outside. The statement asks for float64
#   dividing by N - 1: variances off by 1 / N, at least 0.0003 (the test with 3000 patches)
# The generator keeps the k-th variance 2% above the next, so the space the k components span is well
# defined and no right way comes near the limit.


def _parts(a, k, m, d):
    return a[:k], a[k], a[k + 1 : k + 1 + m * d].reshape(m, d), a[-1]


def _close(got, want):
    return np.abs(got - want) <= TOL * np.maximum(1.0, np.abs(want))


def check(expected, got, args):
    """Every part against the reference's, with one tolerance: the variances, the share, the new
    patches rebuilt, their mean squared error. Nothing here depends on the sign of a component."""
    n, d = args["X"].shape
    m = args["Y"].shape[0]
    k = int(args["k"])
    size = k + 1 + m * d + 1
    if got.shape != (size,):
        return False, (f"wrong shape: expected ({size},), that is {k} variance{'' if k == 1 else 's'}, the share, "
                       f"{m} rebuilt patch{'' if m == 1 else 'es'} of {d} numbers, and the error; got {got.shape}")
    if got.dtype.kind not in "biuf":
        return False, f"wrong type: expected real numbers, got {got.dtype}"
    g = got.astype(np.float64)
    if not np.isfinite(g).all():
        return False, "output contains NaN or infinity"
    var, share, rebuilt, error = _parts(g, k, m, d)
    e_var, e_share, e_rebuilt, e_error = _parts(np.asarray(expected, dtype=np.float64), k, m, d)

    report = []
    bad = ~_close(var, e_var)
    if bad.any():
        i = int(np.argmax(bad))
        why = ""
        if _close(var * (n - 1) / n, e_var).all():
            why = f" Yours are all N / (N - 1) times too large: the statement divides by N = {n}, not by N - 1"
        report.append(f"variances[{i}] (λ{i + 1}) is off: yours is {var[i]:.9g}, the reference has {e_var[i]:.9g}.{why}")
    if not _close(share, e_share):
        report.append(f"the share is off: yours is {share:.9g}, the reference has {e_share:.9g}")

    bad = ~_close(rebuilt, e_rebuilt)
    patches_ok = not bad.any()
    if not patches_ok:
        i, p = (int(v) for v in np.argwhere(bad)[0])
        diff = rebuilt - e_rebuilt
        why = ""
        if m > 1 and np.abs(diff - diff[0]).max() <= 1e-6 * max(1.0, float(np.abs(diff).max())):
            why = (" Every rebuilt patch differs from the reference's by the same patch, so the directions are "
                   "right: look at which mean is subtracted from a new patch, and what is added back")
        elif np.abs(diff).max() <= 1e-3 * max(1.0, float(np.abs(e_rebuilt).max())):
            why = " It is right to a few digits only: was something computed in float32?"
        report.append(f"rebuilt patch {i} is off: at pixel {p} yours is {rebuilt[i, p]:.9g}, the reference has "
                      f"{e_rebuilt[i, p]:.9g} (largest difference over all {m}: {np.abs(diff).max():.3g}).{why}")
    if not _close(error, e_error):
        why = (" Your rebuilt patches passed, so look at what is counted: the squared distance of each new patch "
               "from its rebuilt one, and the mean of these over the new patches") if patches_ok else ""
        report.append(f"the error is off: yours is {error:.9g}, the reference has {e_error:.9g}.{why}")
    return not report, "; ".join(report)
