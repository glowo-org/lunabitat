import numpy as np

GAP = 0.02      # the k-th variance is at least this much larger than the next, relative to itself
K_MAX = 16      # components asked for
M_MAX = 16      # new patches


def _patches(rng, n, h, w, noise=4.0):
    """n grey patches of h by w pixels, as a uint8 table with one patch per row (pixels row by row).

    What a patch of a photo usually shows: an edge between a darker and a brighter side, a blob, or a
    slow change of light, each at its own brightness, plus sensor noise. Vertical edges are more common
    than horizontal ones, as in photos of streets and rooms, so the first components are not a tie. The
    light of the scene (a slope and a soft spot, the same for every patch of one test) gives the mean
    patch a shape of its own."""
    yy, xx = np.mgrid[0:h, 0:w]
    side = max(h, w)
    y = ((yy + 0.5) - h / 2) / side
    x = ((xx + 0.5) - w / 2) / side
    phi = rng.uniform(0, 2 * np.pi)
    cx, cy = rng.uniform(-0.25, 0.25, 2) * np.array([w, h]) / side
    light = rng.uniform(40, 80) * (x * np.cos(phi) + y * np.sin(phi))
    light = light + rng.uniform(30, 50) * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * 0.2**2))
    out = np.empty((n, h, w))
    kind = rng.choice(3, n, p=[0.5, 0.3, 0.2])
    base = np.clip(rng.normal(125, 22, n), 55, 195)
    for i in range(n):
        if kind[i] == 0:  # an edge: its normal at the angle th, soft over the width s
            u = rng.random()
            th = rng.normal(0, 0.25) if u < 0.45 else np.pi / 2 + rng.normal(0, 0.25) if u < 0.7 else rng.uniform(0, np.pi)
            t = rng.uniform(-0.3, 0.3)
            a = rng.uniform(25, 70) * rng.choice([-1, 1])
            s = rng.uniform(0.02, 0.08)
            shape = a * np.tanh((x * np.cos(th) + y * np.sin(th) - t) / s)
        elif kind[i] == 1:  # a blob, brighter or darker than what is around it
            bx, by = rng.uniform(-0.3, 0.3, 2) * np.array([w, h]) / side
            r = rng.uniform(0.1, 0.25)
            a = rng.uniform(30, 80) * rng.choice([-1, 1])
            shape = a * np.exp(-((x - bx) ** 2 + (y - by) ** 2) / (2 * r * r))
        else:  # light that changes slowly across the patch
            ph = rng.uniform(0, 2 * np.pi)
            shape = rng.uniform(20, 120) * (x * np.cos(ph) + y * np.sin(ph))
        out[i] = base[i] + shape
    out += light + rng.normal(0, noise, out.shape)
    return np.clip(np.rint(out), 0, 255).astype(np.uint8).reshape(n, h * w)


def _well_separated(X, k):
    """What the statement promises of every test: the first k variances are positive, and the k-th is
    clearly larger than the next, so the k directions that are kept span one well defined space."""
    X = np.asarray(X)
    n, d = X.shape
    size_ok = 2 <= n <= 3000 and 1 <= d <= 6144 and (n <= 600 or d <= 256)
    if not (X.dtype == np.uint8 and size_ok and 1 <= k <= min(n - 1, d, K_MAX)):
        return False
    Xc = X - X.mean(axis=0)
    # the smaller of the two products of the centred table with itself has the same variances:
    # cheaper than an SVD, and the tests are made on the Pi too
    lam = np.linalg.eigvalsh((Xc @ Xc.T if n < d else Xc.T @ Xc) / n)
    top = np.append(np.maximum(lam[::-1], 0.0), 0.0)  # past the last one, the variance is zero
    return bool(top[k - 1] > 1e-6 * top[0] and top[k - 1] - top[k] >= GAP * top[k - 1])


def _case(X, Y, k, shape, checked=False):
    """One test. `_shape` is hidden from the solution: the height and width of a patch, for the drawing."""
    X, Y = np.asarray(X), np.asarray(Y)
    assert checked or _well_separated(X, k), (X.shape, k)
    assert Y.dtype == np.uint8 and Y.ndim == 2 and Y.shape[1] == X.shape[1] and 1 <= len(Y) <= M_MAX, Y.shape
    assert shape[0] * shape[1] == X.shape[1]
    return {"X": X, "Y": Y, "k": k, "_shape": np.array(shape)}


def _photo(rng, n, m, h, w, k):
    """n patches to learn from and m new ones, cut from one scene. Drawn again until the test is well
    separated: most often the first draw is."""
    for _ in range(20):
        P = _patches(rng, n + m, h, w)
        if _well_separated(P[:n], k):
            return _case(P[:n], P[n:], k, (h, w), checked=True)
    raise AssertionError((n, h, w, k))


def _random(rng, n, d, k, low=0, high=256):
    for _ in range(200):
        X = rng.integers(low, high, (n, d)).astype(np.uint8)
        if _well_separated(X, k):
            return X
    raise AssertionError((n, d, k))


def tests():
    rng = np.random.default_rng(1600)
    u8 = lambda rows: np.array(rows, dtype=np.uint8)
    new = lambda m, d, low=0, high=256: rng.integers(low, high, (m, d)).astype(np.uint8)
    example = u8([[80, 20], [20, 100], [70, 75], [30, 45]])
    t = [
        # 0: the Example of the statement, by hand: mean (50, 60), variances 1250 and 312.5 along
        # (-0.6, 0.8) and (0.8, 0.6); the new patches come back as (39.2, 74.4) and (74, 28), errors 26 and 30.
        # The two columns have different means, so one mean for the whole table is caught here
        _case(example, u8([[60, 90], [50, 10]]), 1, (1, 2)),
        # 1: more patches than pixels, 16 x 16
        _photo(rng, 300, 4, 16, 16, 6),
        # 2: more pixels than patches, 32 x 32
        _photo(rng, 120, 4, 32, 32, 8),
    ]

    # hand-made edges
    t += [
        # one new patch: its own mean is itself. Two patches to learn from: one direction, the line through both
        _case(u8([[10, 200, 30], [14, 197, 42]]), u8([[40, 180, 100]]), 1, (1, 3)),
        # one pixel: the only direction there is, so every new patch comes back whole
        _case(u8([[3], [7], [7], [8], [250]]), u8([[0], [255], [7]]), 1, (1, 1)),
        # the Example with both components kept: nothing is lost, the error is 0
        _case(example, u8([[60, 90], [50, 10], [0, 255]]), 2, (1, 2)),
        # as many components as centred patches can have, k = N - 1 < D: new patches still lose something
        _case(_random(rng, 4, 6, 3), new(5, 6), 3, (2, 3)),
        # as many components as pixels, k = D < N
        _case(_random(rng, 10, 3, 3), new(4, 3), 3, (1, 3)),
    ]
    # a pixel that is the same in every patch to learn from (burnt out), and every patch there twice.
    # Among the new ones: two of the old patches, and patches in which that pixel is not burnt out
    X = _random(rng, 6, 5, 2)
    X[:, 2] = 255
    t.append(_case(np.vstack([X, X]), np.vstack([X[:2], new(3, 5)]), 2, (1, 5)))
    # bright patches that differ by a few grey levels, and dark ones: the mean is far larger than the
    # spread. New: patches like them, a black one and a white one
    t.append(_case(_random(rng, 20, 16, 3, 246, 256), np.vstack([new(4, 16, 246, 256), u8([[0] * 16, [255] * 16])]), 3, (4, 4)))
    t.append(_case(_random(rng, 30, 9, 4, 0, 6), np.vstack([new(3, 9, 0, 6), u8([[255] * 9])]), 4, (3, 3)))
    # as many patches as pixels: a square table
    t.append(_photo(rng, 64, 8, 8, 8, 4))

    # growing, tall tables and wide ones
    for n, m, h, w, k in [
        (50, 1, 8, 8, 3),
        (600, 16, 8, 8, 8),
        (120, 6, 12, 12, 5),
        (300, 16, 16, 16, 16),
        (200, 10, 32, 32, 8),
        (400, 12, 24, 32, 10),
        (600, 16, 32, 32, 12),
        (150, 8, 48, 48, 6),
        (600, 16, 48, 48, 16),
    ]:
        t.append(_photo(rng, n, m, h, w, k))

    # the largest wide ones. The first two have 4096 pixels: there the covariance matrix still fits in
    # memory, and its eigenvectors take more than ten times as long as the reference. The last three have 6144.
    for n, m, h, w, k in [
        (600, 16, 64, 64, 16),
        (600, 8, 64, 64, 8),
        (300, 12, 96, 64, 12),
        (600, 16, 96, 64, 16),
        (40, 4, 96, 64, 5),
    ]:
        t.append(_photo(rng, n, m, h, w, k))
    # the largest tall one: here D x D is small and N x N is not, so the work has to be done on the smaller side
    t.append(_photo(rng, 3000, 16, 16, 16, 12))
    return t
