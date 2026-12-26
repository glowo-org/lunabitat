import numpy as np

import demo


def painted(rng, h, w, n):
    img = np.zeros((h, w), np.int64)
    for k in range(1, n + 1):
        y0, x0 = rng.integers(0, h), rng.integers(0, w)
        hh, ww = rng.integers(1, max(2, h // 8)), rng.integers(1, max(2, w // 8))
        img[y0 : y0 + hh, x0 : x0 + ww] = k
    ids = np.unique(img)
    ids = ids[ids > 0]
    remap = np.zeros(n + 1, np.int64)
    remap[ids] = np.arange(1, len(ids) + 1)
    return remap[img]


def grid(rng, size, cell, n):
    """n components, the most the page allows: a small rectangle in each of n cells of a grid, ids in random order."""
    img = np.zeros((size, size), np.int64)
    per_row = size // cell
    ids = rng.permutation(n) + 1
    for i, at in zip(ids, rng.permutation(per_row**2)[:n]):
        y0, x0 = cell * (at // per_row) + rng.integers(0, 4), cell * (at % per_row) + rng.integers(0, 4)
        img[y0 : y0 + rng.integers(1, cell - 4), x0 : x0 + rng.integers(1, cell - 4)] = i
    return img


def tests():
    rng = np.random.default_rng(63)
    t = [{"labels": np.array([[1, 1, 0], [0, 2, 2], [0, 0, 2]])}, {"labels": np.array([[1]])}, {"labels": np.array([[0, 0], [0, 1]])}]
    for (h, w), n in [((30, 40), 6), ((256, 256), 200), ((1024, 768), 3000), ((2048, 2048), 30000)]:
        t.append({"labels": painted(rng, h, w, n)})
    # illustrative sample (F-007)
    t.append({"labels": demo.labels(demo.mask())})
    t.append({"labels": grid(np.random.default_rng(64), 2048, 14, 20_000)})
    return t
