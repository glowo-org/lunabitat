import numpy as np

SHOWN = 6      # at most this many components are drawn
NEW = 4        # and this many new patches beside what comes back of them
GAP = 4        # white pixels between two tiles
WIDE = 384     # the widest picture the judge keeps as it is
TOL = 1e-6     # as in check.py: a difference inside it is rounding, and not worth a picture


def _split(out, k, m, d):
    """The output as (variances, share, rebuilt, error), or None when it does not have that shape."""
    if out is None or np.shape(out) != (k + 1 + m * d + 1,) or np.asarray(out).dtype.kind not in "biuf":
        return None
    out = np.asarray(out, dtype=np.float64)
    if not np.isfinite(out).all():
        return None
    return out[:k], float(out[k]), out[k + 1 : -1].reshape(m, d), float(out[-1])


def _levels(patch):
    """Grey levels as they are: 0 black, 255 white."""
    return np.clip(np.rint(patch), 0, 255).astype(np.uint8)


def _signed(component):
    """A component as a picture: 0 is mid-grey, positive entries brighter, negative ones darker, scaled
    to its own entry of largest size."""
    top = float(np.abs(component).max())
    return _levels(127.5 + 127.5 * component / top) if top > 0 else np.full(component.shape, 128, np.uint8)


def _strip(tiles, shape, rows=1):
    """Tiles of one size side by side, in `rows` rows, blown up as far as the width allows."""
    h, w = shape
    cols = -(-len(tiles) // rows)
    zoom = max(1, min(96 // max(h, w), (WIDE - GAP * (cols - 1)) // (cols * w)))
    big = [np.repeat(np.repeat(t.reshape(h, w), zoom, 0), zoom, 1) for t in tiles]
    big += [np.full_like(big[0], 255)] * (rows * cols - len(big))
    lines = []
    for r in range(rows):
        line = big[r * cols]
        for t in big[r * cols + 1 : (r + 1) * cols]:
            line = np.hstack([line, np.full((line.shape[0], GAP), 255, np.uint8), t])
        lines.append(line)
    pic = lines[0]
    for line in lines[1:]:
        pic = np.vstack([pic, np.full((GAP, pic.shape[1]), 255, np.uint8), line])
    return pic


def _numbers(a, digits=6):
    with np.printoptions(precision=digits, suppress=True, linewidth=110, threshold=400):
        return np.array2string(np.asarray(a, dtype=np.float64) + 0.0)


def _learnt(X, k):
    """The mean patch and the first components of a sample test, for the picture only. Each component
    is drawn with its entry of largest size positive, so that the picture is the same on every machine."""
    mean = X.mean(axis=0)
    _, _, vt = np.linalg.svd(X - mean, full_matrices=False)
    q = vt[:k].copy()
    q *= np.where(q[np.arange(len(q)), np.abs(q).argmax(axis=1)] < 0, -1.0, 1.0)[:, None]
    return mean, q


def _answer(v, Y, shape, parts, pictures, whose):
    """The panels of one answer: the new patches above what it rebuilt of them, then its numbers."""
    var, share, rebuilt, error = parts
    k, m = len(var), len(Y)
    numbers = f"variances\n{_numbers(var)}\nshare of the whole variance\n{share:.6f}\nmean squared error of the new patches\n{error:.9g}"
    if not pictures:
        return [v.text(_numbers(rebuilt), f"{whose}rebuilt patches, one per row"), v.text(numbers, f"{whose}variances, share and error")]
    n = min(m, NEW)
    pairs = [_levels(p) for p in Y[:n]] + [_levels(p) for p in rebuilt[:n]]
    title = (f"the first {n} of {m} new patches" if m > n else f"the {m} new patch{'' if m == 1 else 'es'}") + f", and {whose}rebuilt ones"
    return [
        v.image(_strip(pairs, shape, rows=2), title,
                f"top: the new patch. Bottom: what its {k} score{'' if k == 1 else 's'} bring back"),
        v.text(numbers, f"{whose}variances, share and error"),
    ]


def render(args, expected, got, v):
    """The patches to learn from and the new ones; what is learnt, as pictures (the mean patch and the
    first components: a component has one number per pixel, so it is a patch too); then the new patches
    above what their scores bring back. A submission is drawn the same way, with where it differs."""
    X, Y = np.asarray(args["X"]), np.asarray(args["Y"])
    k = int(args["k"])
    n, d = X.shape
    m = len(Y)
    shape = tuple(int(s) for s in args.get("_shape", (1, d)))
    pictures = d > 16 and shape[0] * shape[1] == d

    learnt = []
    if pictures:
        a, b = min(n, 8), min(m, 8)
        what = f"{n} patches of {shape[0]} x {shape[1]} = {d} pixels to learn from, {m} new, k = {k}"
        inputs = [v.image(_strip([X[i] for i in range(a)], shape, rows=2 if a > 4 else 1), f"X: the first {a} of {n} patches", what),
                  v.image(_strip([Y[i] for i in range(b)], shape, rows=2 if b > 4 else 1),
                          f"Y: the first {b} of {m} new patches" if m > b else f"Y: the {m} new patch{'' if m == 1 else 'es'}")]
        mean, q = _learnt(X, min(k, SHOWN))
        learnt = [v.image(_strip([_levels(mean)], shape), "the mean patch of X"),
                  v.image(_strip([_signed(c) for c in q], shape, rows=2 if len(q) > 3 else 1),
                          f"components 1 to {len(q)}" if len(q) > 1 else "component 1",
                          "mid-grey is 0, brighter is positive, darker is negative; each scaled to its own largest entry"
                          + (f"; {k - len(q)} more not drawn" if k > len(q) else ""))]
    else:
        what = f"{n} patches of {d} pixel{'' if d == 1 else 's'} to learn from, {m} new, k = {k}"
        inputs = [v.text(X if n <= 12 else f"array of shape {X.shape}", "X, one patch per row", what),
                  v.text(Y, "Y, one new patch per row")]
    rows = [{"label": "Input", "panels": inputs}]

    want = _split(expected, k, m, d)
    if want is not None:
        rows.append({"label": "Reference", "panels": learnt + _answer(v, Y, shape, want, pictures, "")})

    if got is not None:
        mine = _split(got, k, m, d)
        if mine is None:
            if np.shape(got) != (k + 1 + m * d + 1,):
                text = f"an array of shape ({k + 1 + m * d + 1},) was expected, yours has shape {np.shape(got)}"
            else:
                text = "the output holds NaN or infinity, or is not an array of numbers"
            rows.append({"label": "Yours", "panels": [v.text(text, "Yours")]})
        else:
            panels = _answer(v, Y, shape, mine, pictures, "your ")
            if want is not None:
                diff = np.abs(mine[2] - want[2])
                if pictures and (diff > TOL * np.maximum(1.0, np.abs(want[2]))).any():
                    shown = diff[: min(m, NEW)]
                    panels.insert(1, v.image(_strip([_levels(255 * t / diff.max()) for t in shown], shape),
                                             "where your rebuilt patches differ", f"white is the largest difference, {diff.max():.3g} grey levels"))
                rel = np.abs(mine[0] - want[0]) / np.maximum(1.0, np.abs(want[0]))
                notes = [f"variances: largest relative difference = {rel.max():.3g}",
                         f"share: yours {mine[1]:.6f}, reference {want[1]:.6f}",
                         f"rebuilt patches: largest |yours - reference| = {diff.max():.3g}",
                         f"error: yours {mine[3]:.9g}, reference {want[3]:.9g}"]
                panels.append(v.text("\n".join(notes), "check"))
            rows.append({"label": "Yours", "panels": panels})
    return rows
