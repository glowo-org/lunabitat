"""Four tests of 50 hidden filters each: blurs, sharpeners, edge filters, weights of any sign.

Every weight is from -3 to 3, and the nine add up to 1 (edge filters: to 0). No filter looks like itself turned or
mirrored, so weights that are read in the wrong direction are always wrong.
"""
import numpy as np

GAMES = 50
KINDS = ("blur", "sharpener", "edge", "any")
LARGEST = 3.0
APART = 0.1  # how far some weight must be from the one that takes its place when the filter is turned or mirrored

# at the edge of what the page promises, written out: a weight of exactly 3, and of exactly -3
BY_HAND = {
    "sharpener": [[[-0.1, -0.2, -0.3], [-0.4, 3.0, -0.15], [-0.25, -0.35, -0.25]]],
    "edge": [[[3.0, -1.0, 0.0], [-2.0, 0.5, 0.0], [-0.5, 0.0, 0.0]], [[-3.0, 1.0, 0.0], [2.0, -0.5, 0.0], [0.5, 0.0, 0.0]]],
    # a weight of -3 also where the nine add up to 1: black on a gray of 85 gives a sum of 340 there, and it is cut
    "any": [[[-3.0, 1.0, 0.5], [2.0, 0.5, 0.0], [0.0, 0.0, 0.0]], [[3.0, -1.0, -0.5], [0.0, 0.5, 0.0], [-1.0, 0.0, 0.0]]],
}


def _raw(rng, kind):
    if kind == "blur":
        a = rng.random((3, 3)) ** 2
        return a / a.sum()
    if kind == "sharpener":
        return -rng.uniform(0.03, 0.35, (3, 3))
    if kind == "edge":
        a = rng.normal(size=(3, 3))
        a -= a.mean()
        return a * rng.uniform(1, LARGEST) / np.abs(a).max()
    a = rng.uniform(-1.5, 1.5, (3, 3))
    return a + (1 - a.sum()) / 9


def _filter(rng, kind):
    while True:
        k = np.round(_raw(rng, kind), 4)
        k[1, 1] = 0
        k[1, 1] = round((0 if kind == "edge" else 1) - k.sum(), 4)  # the middle weight brings the sum to 1 or 0
        if _fits(k) and (kind != "blur" or k.min() >= 0):  # rounding may push a middle weight of 0 below it
            return k


def _fits(k):
    others = [np.rot90(m, r) for m in (k, k.T) for r in range(4)][1:]
    return np.abs(k).max() <= LARGEST and min(np.abs(k - m).max() for m in others) >= APART


def tests():
    rng = np.random.default_rng(3108)
    out = []
    for kind in KINDS:
        filters = [np.array(k) for k in BY_HAND.get(kind, [])]
        assert all(_fits(k) for k in filters)
        out.append({"_weights": np.stack(filters + [_filter(rng, kind) for _ in range(GAMES - len(filters))])})
    return out
