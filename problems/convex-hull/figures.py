"""The figure of convex-hull (D-020, D-022). The problem has no variants: the function gets p = None.

Image coordinates: x is the column (to the right), y the row (down), and pixel (x, y) is the square around
its centre, from x - 0.5 to x + 0.5 and y - 0.5 to y + 0.5.

Gray squares are the foreground pixels, green is the hull and its vertices, purple the vertex the list
starts from; a hollow point lies on a hull edge and is no vertex.
"""
import math

from draw import Plane

PIXEL = "#d3d7dd"  # a foreground pixel: points and lines in every role colour show on it

# the mask of the statement's Example, its hull in the order the problem asks for, and the pixels on an edge
EXAMPLE = [".##..",
           "####.",
           ".####",
           "..#.."]
HULL = [(0, 1), (2, 3), (4, 2), (2, 0), (1, 0)]
ON_EDGE = [(1, 2), (3, 1)]


def _image(shape, scale):
    """The pixels of `shape`, with the column numbers on top and the row numbers on the left."""
    w, h = len(shape[0]), len(shape)
    room = 26 / scale  # for the numbers, on two sides only
    f = Plane(x=(-0.5 - room, w - 0.5), y=(-0.5 - room, h - 0.5), y_down=True, scale=scale, pad=4)
    filled = {(y, x): PIXEL for y, line in enumerate(shape) for x, c in enumerate(line) if c == "#"}
    f.matrix([[""] * w for _ in range(h)], at=(-0.5, -0.5), cell=scale, fills=filled, shade=1, brackets=False,
             heads=[str(x) for x in range(w)], names=[str(y) for y in range(h)])
    return f


def _outwards(q, d):
    """A step of d pixels from the vertex q away from the middle of the hull."""
    cx, cy = sum(v[0] for v in HULL) / len(HULL), sum(v[1] for v in HULL) / len(HULL)
    n = math.dist(q, (cx, cy))
    return (q[0] - cx) / n * d, (q[1] - cy) / n * d


def hull(p):
    """The Example's mask with its hull: arrows in the order of the list, the vertices numbered."""
    f, r = _image(EXAMPLE, 62), 4.5
    f.polygon(HULL, "green", opacity=0.13, stroke=False)
    for a, b in zip(HULL, HULL[1:] + HULL[:1]):
        cut = 1 - (r + 2) / (math.dist(a, b) * f.s)  # the head ends at the rim of the next point
        f.arrow(a, (a[0] + (b[0] - a[0]) * cut, a[1] + (b[1] - a[1]) * cut), "green", width=2.2)
    for q in ON_EDGE:
        f.point(q, color="green", r=r, hollow=True)
    for k, q in enumerate(HULL):
        f.point(q, color="green" if k else "purple", r=r if k else r + 1.5)
        f.label(q, str(k + 1), "green" if k else "purple", offset=_outwards(q, 17), upright=True)
    return f
