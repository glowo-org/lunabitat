import numpy as np

SHOWN = 12  # largest n whose numbers are written out


def _numbers(a):
    """Small arrays as text. A matrix that holds 1e-20 beside 1 must not show it as 0."""
    a = np.asarray(a, dtype=np.float64) + 0.0  # -0.0 shows as 0
    size = np.abs(a[np.isfinite(a) & (a != 0)])
    wide = size.size > 0 and (size.max() / size.min() > 1e8 or size.min() < 1e-4)
    with np.printoptions(precision=4, suppress=not wide, linewidth=120, threshold=400):
        return np.array2string(a)


def _split(out, n):
    """The output as (perm, L, U), or None when it does not have the right shape."""
    if out is None or np.shape(out) != (2 * n + 1, n) or np.asarray(out).dtype.kind not in "biuf":
        return None
    out = np.asarray(out, dtype=np.float64)
    return out[0], out[1 : n + 1], out[n + 1 :]


def _is_permutation(perm, n):
    return bool(np.all(perm == np.round(perm))) and sorted(perm.tolist()) == list(range(n))


def _factors(v, parts, n):
    perm, l, u = parts
    order = perm.astype(np.int64) if np.all(np.isfinite(perm)) and np.all(perm == np.round(perm)) else perm
    if n > SHOWN:
        return [v.text(f"perm ({n},), L ({n}, {n}), U ({n}, {n})", "factors")]
    return [v.text(str(order), "perm"), v.text(_numbers(l), "L"), v.text(_numbers(u), "U")]


def render(args, expected, got, v):
    """A, then the factors as three arrays; for a submission also the two numbers the judge looks
    at: the largest multiplier and how far L @ U is from A[perm]."""
    a = np.asarray(args["A"], dtype=np.float64)
    n = a.shape[0]
    rows = [{"label": "Input", "panels": [v.text(_numbers(a) if n <= SHOWN else f"a matrix of shape {a.shape}", "A")]}]
    want = _split(expected, n)
    if want is not None:
        rows.append({"label": "Reference (with ties, other factors are right too)", "panels": _factors(v, want, n)})
    if got is not None:
        mine = _split(got, n)
        if mine is None:
            rows.append({"label": "Yours", "panels": [v.text(f"an array of shape ({2 * n + 1}, {n}) was expected, yours has shape {np.shape(got)}", "Yours")]})
        else:
            perm, l, u = mine
            panels = _factors(v, mine, n)
            if not np.isfinite(np.asarray(got, dtype=np.float64)).all():
                panels.append(v.text("the output holds NaN or infinity", "check"))
            elif not _is_permutation(perm, n):
                panels.append(v.text(f"perm is not a permutation of 0..{n - 1}", "check"))
            else:
                gap = np.abs(a[perm.astype(np.int64)] - l @ u).max()
                panels.append(v.text(f"largest |entry of L| = {np.abs(l).max():.6g}\nlargest |A[perm] - L @ U| = {gap:.3g}", "check"))
            rows.append({"label": "Yours", "panels": panels})
    return rows
