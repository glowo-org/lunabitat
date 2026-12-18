# Patterns of +1 and -1, without the factor 1/2: they are at right angles but have length 2, so
# every coordinate comes out twice too large, the patch built from them four times, the length twice.
import math
from fractions import Fraction

# the four patterns as (top left, top right, bottom left, bottom right): flat, left-right,
# top-bottom, checker; every entry is +1/2 or -1/2, so each has length 1
HALF = Fraction(1, 2)
PATTERNS = [[HALF * s for s in signs] for signs in ([1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1])]


def pixels(p):
    x = p["patch"]["x"]
    return [x[0][0], x[0][1], x[1][0], x[1][1]]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def built(c, which):
    """The patch c_k h_k summed over the patterns `which`, as two rows of two."""
    flat = [sum(c[k] * PATTERNS[k][n] for k in which) for n in range(4)]
    return [[float(flat[0]), float(flat[1])], [float(flat[2]), float(flat[3])]]


def by_size(c):
    """The four patterns, from the coordinate of largest size to the smallest."""
    return sorted(range(4), key=lambda k: -abs(c[k]))


def answer(p):
    raw = [[2 * v for v in h] for h in PATTERNS]
    c = [dot(h, pixels(p)) for h in raw]
    order = by_size(c)
    flat = [sum(c[k] * raw[k][n] for k in order[:2]) for n in range(4)]
    return {"c": [float(v) for v in c], "rebuilt": [[float(flat[0]), float(flat[1])], [float(flat[2]), float(flat[3])]],
            "error": math.sqrt(sum(c[k] ** 2 for k in order[2:]))}
