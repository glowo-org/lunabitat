import numpy as np

# What a camera's curve can look like, as exposure against pixel value, both from 0 to 1.


def gamma(g):
    return lambda x: x**g


def srgb(x):
    """The sRGB decoding curve: a short straight piece near black, then a power."""
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)


def toe_and_shoulder(a):
    """A film-like camera: it compresses the darkest and the brightest exposures, so the curve that
    undoes it is steep at both ends. The smaller `a`, the steeper. A polynomial needs a high degree
    and large coefficients to follow it, which is what makes a careless solver lose digits."""
    return lambda x: 0.5 + np.log((x + a) / (1 - x + a)) / (2 * np.log((1 + a) / a))


def _spread(rng, n):
    """Pixel values anywhere between 0 and 1, the darkest and the brightest close to the ends."""
    x = rng.uniform(0, 1, n)
    x[0], x[1] = rng.uniform(0.0, 0.005), rng.uniform(0.995, 1.0)
    return rng.permutation(x)


def _levels(rng, n, levels=255):
    """Pixel values as an 8-bit camera stores them: k / 255, most levels many times over."""
    x = rng.integers(0, levels + 1, n) / levels
    x[:2] = 0.0, 1.0
    return rng.permutation(x)


def _patches(rng, n, patches):
    """A chart: a few gray patches, each measured many times, every reading a little different."""
    centres = (np.arange(patches) + rng.uniform(0.2, 0.8, patches)) / patches
    centres[0], centres[-1] = 0.004, 0.996
    x = centres[rng.integers(0, patches, n)] + rng.normal(0, 0.15 / patches, n)
    x[:patches] = centres  # every patch is there at least once
    return rng.permutation(np.clip(x, 0.0, 1.0))


def _case(rng, x, curve, degree, noise, query):
    y = curve(x) + rng.normal(0, noise, len(x))
    return {"x": x, "y": y, "degree": degree, "query": query}


def _lut(levels):
    return np.arange(levels + 1) / levels


def tests():
    rng = np.random.default_rng(1500)
    lut = _lut(255)
    t = [
        # 0: the Example of the statement, by hand: R = [[2, 1], [0, 1]], the line 0.2 + 0.7 x
        {"x": np.array([0.0, 0.0, 1.0, 1.0]), "y": np.array([0.1, 0.3, 0.8, 1.0]), "degree": 1,
         "query": np.array([0.0, 0.5, 1.0])},
        # 1: a gamma curve, degree 3: here the normal equations are still accurate
        _case(rng, _spread(rng, 60), gamma(2.2), 3, 0.01, lut),
    ]
    # 2: a camera with a toe and a shoulder, degree 9: the first test on which A^T A has lost the answer.
    # It stands before every test of degree 10: there the Cholesky factorisation of A^T A is so close
    # to breaking down that whether it raises depends on the machine; at degree 9 it never does.
    # figures.py `KEPT`, and the float32 error in the statement, were measured on this test: measure again
    # if it changes.
    t.append(_case(rng, _spread(rng, 2000), toe_and_shoulder(0.01), 9, 0.004, lut))

    # hand-made edges
    t += [
        # degree 0: the fit is the mean, R = [[sqrt(N)]]
        {"x": np.array([0.0, 1.0]), "y": np.array([0.2, 0.6]), "degree": 0, "query": np.array([0.3])},
        {"x": np.array([1.0, 0.25, 0.0, 0.5]), "y": np.array([0.9, 0.1, 0.0, 0.3]), "degree": 0, "query": lut},
        # as many samples as unknowns: the line through two points, the cubic through four
        {"x": np.array([1.0, 0.0]), "y": np.array([0.75, 0.25]), "degree": 1, "query": np.array([0.0, 1.0, 0.5])},
        {"x": np.array([0.5, 0.0, 1.0, 0.25]), "y": np.array([0.2, 0.0, 1.0, 0.05]), "degree": 3,
         "query": np.linspace(0, 1, 9)},
        # three pixel values, each four times: A still has three independent columns
        {"x": np.tile([0.0, 0.5, 1.0], 4), "y": np.tile([0.0, 0.2, 1.0], 4) + rng.normal(0, 0.02, 12), "degree": 2,
         "query": lut},
        # every exposure the same: the fit is that constant
        {"x": _spread(rng, 40), "y": np.full(40, 0.5), "degree": 5, "query": lut},
        # every exposure zero: the fit is zero, R is still asked
        {"x": _spread(rng, 30), "y": np.zeros(30), "degree": 4, "query": lut},
        # samples exactly on a parabola, fitted with degree 6: the higher coefficients come out as zero
        _case(rng, _spread(rng, 50), lambda x: 0.1 + 0.2 * x + 0.7 * x**2, 6, 0.0, lut),
        # one query; queries in no order, with repeats
        _case(rng, _spread(rng, 80), gamma(1.8), 4, 0.01, np.array([0.5])),
        _case(rng, _spread(rng, 80), srgb, 5, 0.005, rng.choice(lut, 40)),
    ]

    # growing degree, small enough to read: every kind of sample and of curve
    t += [
        _case(rng, _levels(rng, 300), gamma(2.4), 2, 0.01, lut),
        _case(rng, _patches(rng, 400, 12), srgb, 4, 0.005, lut),
        _case(rng, _spread(rng, 500), toe_and_shoulder(0.05), 5, 0.01, lut),
        _case(rng, _levels(rng, 800), toe_and_shoulder(0.02), 6, 0.005, lut),
        _case(rng, _patches(rng, 1000, 24), gamma(2.2), 7, 0.01, lut),
        _case(rng, _spread(rng, 1500), toe_and_shoulder(0.01), 7, 0.005, _lut(1023)),
        _case(rng, _levels(rng, 2000), toe_and_shoulder(0.02), 8, 0.005, lut),
        _case(rng, _spread(rng, 2000), srgb, 8, 0.002, lut),
        _case(rng, _patches(rng, 2000, 40), toe_and_shoulder(0.01), 9, 0.005, lut),
        _case(rng, _spread(rng, 1200), toe_and_shoulder(0.02), 10, 0.005, lut),
        _case(rng, _levels(rng, 2000), toe_and_shoulder(0.01), 10, 0.004, lut),
        _case(rng, _spread(rng, 2000), gamma(2.2), 10, 0.01, _lut(4095)),
        # few samples for the degree: the curve wiggles between them, with large coefficients
        _case(rng, _spread(rng, 60), toe_and_shoulder(0.02), 10, 0.01, lut),
    ]

    # the largest ones: every pixel of a frame is a sample. An array with one row and one column per
    # sample does not fit in memory here, and a Python loop over the samples is too slow.
    for n, curve, degree, noise in [
        (100_000, toe_and_shoulder(0.01), 9, 0.005),
        (150_000, toe_and_shoulder(0.02), 10, 0.005),
        (200_000, toe_and_shoulder(0.01), 10, 0.004),
        (200_000, srgb, 10, 0.01),
        (200_000, toe_and_shoulder(0.01), 10, 0.01),
    ]:
        t.append(_case(rng, _spread(rng, n), curve, degree, noise, _lut(4095)))
    t.append(_case(rng, _levels(rng, 200_000), toe_and_shoulder(0.01), 10, 0.005, lut))
    for case in t:  # what the statement promises
        x, n = case["x"], case["degree"] + 1
        assert x.min() >= 0 and x.max() <= 1 and x.min() <= 0.005 and x.max() >= 0.995
        assert n <= len(np.unique(x)) and len(x) == len(case["y"]) <= 200_000 and 1 <= len(case["query"]) <= 4096
        assert case["query"].min() >= 0 and case["query"].max() <= 1
    return t
