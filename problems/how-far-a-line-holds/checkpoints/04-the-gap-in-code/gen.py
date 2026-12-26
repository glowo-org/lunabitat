"""Tests: arrays of u, from the smallest sizes the statement allows to the largest."""
import numpy as np


def _spread(rng, n, low, high):
    """n numbers whose sizes are spread evenly over the powers of ten from 10^low to 10^high, with both signs."""
    return 10 ** rng.uniform(low, high, n) * rng.choice([-1.0, 1.0], n)


def tests():
    rng = np.random.default_rng(1400)
    # written out, not 10.0 ** k: on some processors numpy's power is one rounding below 1e-30, and the smallest size promised is 1e-30
    decades = np.array([float(f"1e{k}") for k in range(-30, 3)])
    t = [
        # 0: the Example of the statement; 1: twelve words of an answer after one small training step
        np.array([1.0, -1.0, 0.1, 0.0]),
        np.round(rng.normal(0, 3e-5, 12), 7),
        # by hand: nothing changed; the smallest sizes; the largest ones, where the line does not matter or is all there is
        np.array([0.0]),
        np.zeros(5),
        np.array([1e-30, -1e-30, 3e-30, 1e-25, -1e-20]),
        np.array([700.0, -700.0, 350.0, -350.0, 40.0, -40.0]),
        np.concatenate([decades, -decades]),
        # where the plain formula has lost its digits, and a parabola alone is not enough yet
        np.concatenate([k * 10.0 ** np.arange(-9, 0) for k in (2, 3, 5, 7)]),
        _spread(rng, 300, -9, -5),
        # where one has to change over from the parts to the formula: every size counts here
        _spread(rng, 2000, -5, -2),
        _spread(rng, 2000, -2, 1),
        # everything at once
        _spread(rng, 1500, -30, np.log10(700)),
        rng.uniform(-700, 700, 1000),
        np.where(rng.random(1000) < 0.5, 0.0, rng.normal(0, 1e-4, 1000)),
    ]
    # the largest ones: a million words. The model has hardly moved, has moved a little, has moved far
    for spread in (1e-5, 1e-2, 0.15, 3.0):
        t.append(rng.normal(0, spread, 1_000_000))
    t.append(_spread(rng, 1_000_000, -30, np.log10(700)))
    for u in t:  # what the statement promises
        size = np.abs(u[u != 0])
        assert u.dtype == np.float64 and 1 <= u.size <= 10**6, f"{u.dtype}, {u.size} values"
        assert (size >= 1e-30).all() and (size <= 700).all(), f"sizes from {size.min()!r} to {size.max()!r}"
    return [{"u": u} for u in t]
