"""The figure of classify-shapes (D-020, D-022). The problem has no variants: the function gets p = None.

Blue is the shape, the dashed purple circle the smallest one around its centroid (the dot) that holds it,
and gray the part of that circle the shape leaves empty. The figure writes no number: the shares are what
the learner measures.
"""
import math

from draw import canvas

BIG, SMALL = 52, 30  # radius of the enclosing circle, in pixels of the page
INNER, OUTER = 14, 38  # the gap between two shapes of one class, and between two classes
CLASSES = [("circle", 0, 0, 0), ("square", 4, 12, 50), ("triangle", 3, -90, -52)]  # name, corners, and the turn of each size in degrees

WORDS = {
    "en": {"circle": "circle", "square": "square", "triangle": "triangle"},
    "vi": {"circle": "hình tròn", "square": "hình vuông", "triangle": "tam giác đều"},
}


def _ring(centre, r, n, turn=0.0):
    """n points evenly spaced on a circle: the corners of a regular polygon, or with many the circle itself."""
    return [(centre[0] + r * math.cos(math.radians(turn + 360 * k / n)),
             centre[1] + r * math.sin(math.radians(turn + 360 * k / n))) for k in range(n)]


def same_share(p, lang="en"):
    """Each class at two sizes and turns, in its enclosing circle."""
    group = 2 * BIG + INNER + 2 * SMALL
    f = canvas(3 * group + 2 * OUTER + 8, 2 * BIG + 36)
    middle = 4 + BIG
    for k, (name, corners, *turns) in enumerate(CLASSES):
        left = 4 + k * (group + OUTER)
        for x, r, turn in ((left + BIG, BIG, turns[0]), (left + 2 * BIG + INNER + SMALL, SMALL, turns[1])):
            circle = _ring((x, middle), r, 120)
            f.polygon(circle, "gray", opacity=0.16, stroke=False)
            f.polygon(_ring((x, middle), r, corners, turn) if corners else circle, "blue", opacity=0.6, stroke=False)
            f.polygon(circle, "purple", opacity=0, width=1.6, dashed=True)
            f.point((x, middle), color="ink", r=2.2)
        f.note((left + group / 2, middle + BIG + 18), WORDS[lang][name], "ink")
    return f
