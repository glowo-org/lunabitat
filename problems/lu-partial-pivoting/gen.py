import numpy as np


def perspective_system(src, dst):
    """The matrix of the 8 equations that cv2.getPerspectiveTransform writes for four matches,
    in OpenCV's layout: the x equations of the four matches, then their y equations."""
    a = np.zeros((8, 8))
    for i, ((x, y), (xd, yd)) in enumerate(zip(src, dst)):
        a[i, :3] = a[i + 4, 3:6] = x, y, 1
        a[i, 6:] = -x * xd, -y * xd
        a[i + 4, 6:] = -x * yd, -y * yd
    return a


def _signs(rng, n):
    """A matrix of +1 and -1, invertible: every column is a tie from the first step on."""
    while True:
        a = rng.choice([-1.0, 1.0], size=(n, n))
        if abs(np.linalg.det(a)) > 0.5:
            return a


def _small_integers(rng, n, lo, hi):
    while True:
        a = rng.integers(lo, hi + 1, size=(n, n)).astype(float)
        if abs(np.linalg.det(a)) > 0.5:
            return a


def tests():
    rng = np.random.default_rng(1400)
    t = [
        # the example of the statement: a zero in the corner, a negative pivot, an exchange in both steps
        np.array([[0, 4, 1], [2, 1, 3], [-4, 2, 2]], float),
        # the statement's tiny pivot: without an exchange, L @ U has 0 where A has 1
        np.array([[1e-20, 1], [1, 1]]),
        # cv2.getPerspectiveTransform on the corners of a 640x480 image: the first corner is (0, 0)
        perspective_system([(0, 0), (640, 0), (640, 480), (0, 480)], [(30, 50), (600, 20), (620, 470), (10, 440)]),
        np.array([[-3.5]]),
        np.array([[4.0, 1.0], [2.0, 3.0]]),  # nothing to exchange
        np.array([[0.0, 1.0], [1.0, 0.0]]),
        np.eye(5),
        # a permutation matrix with negative entries: one entry per column, and it is negative
        -np.arange(2.0, 8.0)[:, None] * np.eye(6)[[3, 0, 5, 1, 2, 4]],
        # every entry negative: the largest in size is the most negative one
        -np.array([[1, 2, 3, 4], [8, 1, 1, 2], [2, 9, 4, 1], [3, 3, 7, 5]], float),
        np.triu(rng.integers(1, 6, (5, 5))).astype(float),  # already upper triangular
        # lower triangular with a small diagonal: an exchange at every step
        np.tril(rng.integers(2, 9, (6, 6)), -1) + 0.5 * np.eye(6),
        # the leading 2x2 block is almost singular: the second pivot is tiny unless rows move
        np.array([[1, 1, 1], [1, 1 + 1e-14, 2], [1, 2, 3]]),
        _signs(rng, 8),
        _signs(rng, 16),
        _small_integers(rng, 6, -3, 3),
        _small_integers(rng, 12, -9, 9),
    ]
    for n in (3, 7, 20):
        t.append(rng.normal(0, 1, (n, n)))
    # rows of very different sizes
    t.append(rng.normal(0, 1, (40, 40)) * 10.0 ** rng.uniform(-6, 6, (40, 1)))
    # a tiny entry in the corner of an otherwise ordinary matrix
    a = rng.normal(0, 1, (50, 50))
    a[0, 0] = 1e-13
    t.append(a)
    t.append(-np.abs(rng.normal(0, 1, (50, 50))) - 0.01)  # all negative
    t.append(rng.uniform(0, 1, (100, 100)))  # all positive
    t.append(rng.integers(-9, 10, (120, 120)).astype(float))
    # the largest ones are there for the time limit
    for n in (60, 150, 300, 450, 600):
        t.append(rng.normal(0, 1, (n, n)))
    return [{"A": a} for a in t]
