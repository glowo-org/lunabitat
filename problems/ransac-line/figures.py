"""The figure of ransac-line (D-020, D-022). The problem has no variants: the function gets p = None.

`two_fits` shows one cloud of points in the square [0, 100]^2, made as the statement describes: some close
to a line, the rest anywhere. Both lines are computed from these points, which are no test's: the ordinary
least-squares line of all of them, and the line of the pair that the most points agree with. How close a
point must be to agree is this figure's own choice; it is never drawn nor written, the learner picks theirs.

One colour for one role: green is RANSAC's line and the points that agree with it, purple the two points
it was drawn through, orange the least-squares line, gray the other points.
"""
import math
import random

from draw import Plane

ON_LINE, ANYWHERE = 22, 22   # how many points of each kind
SLOPE, START = 0.8, 8        # the line the first kind lies close to: y = START + SLOPE x
SEED = 7
SIDE, SCALE = 100, 3.3

WORDS = {
    "en": {"ls": "least squares", "room": 34},
    "vi": {"ls": "bình phương tối thiểu", "room": 50},  # room: units right of the square, for the names
}


def _cloud(rng):
    n = math.hypot(1, SLOPE)
    points = []
    for _ in range(ON_LINE):
        x, off = rng.uniform(3, 97), rng.gauss(0, 0.5)
        points.append((x - off * SLOPE / n, START + SLOPE * x + off / n))
    return points + [(rng.uniform(2, 98), rng.uniform(2, 98)) for _ in range(ANYWHERE)]


def _least_squares(points):
    """The line y = m x + q with the smallest sum of squared vertical distances, as two of its points."""
    mx, my = sum(x for x, _ in points) / len(points), sum(y for _, y in points) / len(points)
    m = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return (mx, my), (mx + 1, my + m)


def _agree(points, a, b, near=2):
    """The points close to the line through a and b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    return [q for q in points if abs(dx * (q[1] - a[1]) - dy * (q[0] - a[0])) < near * math.hypot(dx, dy)]


def _ransac(points, rng):
    """The random pair whose line the most points agree with, and those points."""
    pairs = [rng.sample(points, 2) for _ in range(200)]
    best = max(pairs, key=lambda pair: len(_agree(points, *pair)))
    return best, _agree(points, *best)


def two_fits(p, lang="en"):
    words, rng = WORDS[lang], random.Random(SEED)
    points = _cloud(rng)
    pair, agree = _ransac(points, rng)
    f = Plane(x=(0, SIDE + words["room"]), y=(0, SIDE), scale=SCALE, pad=6)
    f.polygon([(0, 0), (SIDE, 0), (SIDE, SIDE), (0, SIDE)], "light", opacity=0, width=1)
    square = Plane(x=(0, SIDE), y=(0, SIDE))  # cuts the lines at the square, the names stand right of it
    for (a, b), color, name in [(_least_squares(points), "orange", words["ls"]), (pair, "green", "RANSAC")]:
        ends = sorted(square.visible(a, b))
        f.segment(*ends, color, width=2.4)
        f.label(ends[1], name, color, offset=(8, 0), anchor="start", upright=True)
    for q in points:
        if q in pair:
            f.point(q, color="purple", r=6)
        else:
            f.point(q, color="green" if q in agree else "gray", r=3)
    return f
