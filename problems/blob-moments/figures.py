"""The figure of blob-moments (D-020, D-022). The problem has no variants: the function gets p = None.

A small slanted blob on its pixels, a pixel's middle at its column and row number. Its centre and its angle
are worked out from the mask by the formulas of the page; the blob is chosen so that its centre is a pixel.
"""
import math

from draw import Plane

MASK = [
    "...........",
    ".####......",
    "..#####....",
    "...#####...",
    "....#####..",
    "......####.",
    "...........",
]


def _moments():
    """The foreground pixels (x, y), the centre and the angle."""
    pixels = [(x, y) for y, line in enumerate(MASK) for x, c in enumerate(line) if c == "#"]
    n = len(pixels)
    cx, cy = sum(x for x, _ in pixels) / n, sum(y for _, y in pixels) / n
    mu20, mu02 = sum((x - cx) ** 2 for x, _ in pixels), sum((y - cy) ** 2 for _, y in pixels)
    mu11 = sum((x - cx) * (y - cy) for x, y in pixels)
    return pixels, (cx, cy), 0.5 * math.atan2(2 * mu11, mu20 - mu02)


def blob(p):
    """The blob with its centre, its major axis and the angle from the x axis, y down."""
    h, w = len(MASK), len(MASK[0])
    pixels, (cx, cy), theta = _moments()
    assert (len(pixels), cx, cy) == (23, 5, 3) and round(math.degrees(theta)) == 30  # the caption says so
    f = Plane(x=(-0.5, w - 0.5), y=(-0.5, h - 0.5), y_down=True, scale=40, pad=30)
    for x, y in pixels:
        f.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], "blue", opacity=0.2, stroke=False)
    for x in range(w + 1):
        f.segment((x - 0.5, -0.5), (x - 0.5, h - 0.5), "light", width=1)
    for y in range(h + 1):
        f.segment((-0.5, y - 0.5), (w - 0.5, y - 0.5), "light", width=1)
    for x in range(w):
        f.note((x, -0.5), str(x), offset=(0, -11))
    for y in range(h):
        f.note((-0.5, y), str(y), offset=(-13, 0))
    f.label((w - 0.5, -0.5), "x", "gray", offset=(12, -11))  # each axis named at its far end
    f.label((-0.5, h - 0.5), "y", "gray", offset=(-13, 12))

    def along(r, angle):
        return cx + r * math.cos(angle), cy + r * math.sin(angle)

    f.segment(along(-5.6, theta), along(5.6, theta), "green", width=2.6)
    f.segment((cx, cy), along(5.2, 0), "gray", width=1.6, dashed=True)  # the direction of the x axis
    f.turn_arrow((cx, cy), 2.6, 0, math.degrees(theta), "ink")
    f.label(along(3.0, theta / 2), "\\theta", "ink")
    f.point((cx, cy), r=5)
    f.label((cx, cy), "(c_x, c_y)", "ink", offset=(30, -20))
    return f
