import numpy as np

LIMIT = 1e-10  # the largest error allowed, as a share of the true value


def check(expected, got, args):
    if got.shape != expected.shape:
        return False, f"wrong shape: expected {expected.shape}, got {got.shape}"
    if got.dtype.kind not in "fiu":
        return False, f"expected real numbers, got dtype {got.dtype}"
    bad = ~(np.abs(got - expected) <= LIMIT * np.abs(expected))  # written so that nan is bad
    if not bad.any():
        return True, None
    i = int(np.argmax(bad))
    u, right, yours = args["u"][i], expected[i], got[i]
    share = f", a relative error of {abs(yours - right) / right:.1e}" if right > 0 and np.isfinite(yours) else ""
    return False, f"{int(bad.sum())} of {bad.size} values are too far off; the first is u = {u:.6g}: got {yours:.12g}, expected {right:.12g}{share}"
