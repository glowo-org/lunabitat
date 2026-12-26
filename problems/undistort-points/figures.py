"""The figure of undistort-points (D-020, D-022). The problem has no variants: the function gets p = None.

The lens of the Example, drawn in pixels, v down. Gray is the ideal picture, a grid of straight lines; blue
is what the lens makes of it, as in the sample pictures; green is the ideal point the learner looks for.
"""
from draw import Plane

F, CENTRE, K1 = 100, (50, 40), -0.2  # K and dist of the Example: fx = fy = 100, k1 alone
COLUMNS, ROWS = [-0.6 + 0.2 * k for k in range(7)], [-0.8 + 0.2 * k for k in range(9)]  # normalised x and y
POINT = (0.6, 0.8)  # the last point of the Example, (110, 120): a corner of the grid


def _pixel(x, y):
    return CENTRE[0] + F * x, CENTRE[1] + F * y


def _lens(x, y):
    """The ideal normalised point (x, y) through the forward model of the page: its distorted pixel."""
    radial = 1 + K1 * (x * x + y * y)
    return _pixel(x * radial, y * radial)


def grid(p, lang="en"):
    """A grid of straight lines and its image through the lens, with one corner, before and after."""
    f = Plane(x=(-12, 200), y=(-42, 130), y_down=True, scale=2, pad=4)
    steps = [k / 12 for k in range(13)]
    lines = [[(x, ROWS[0] + t * (ROWS[-1] - ROWS[0])) for t in steps] for x in COLUMNS]
    lines += [[(COLUMNS[0] + t * (COLUMNS[-1] - COLUMNS[0]), y) for t in steps] for y in ROWS]
    for line in lines:
        f.segment(_pixel(*line[0]), _pixel(*line[-1]), "#b6bcc6", width=1.2)
    for line in lines:
        for a, b in zip(line, line[1:]):
            f.segment(_lens(*a), _lens(*b), "blue", width=1.6)
    ideal, seen = _pixel(*POINT), _lens(*POINT)
    f.arrow(ideal, seen, "ink", width=2.2)
    f.point(ideal, color="green", r=5)
    f.point(seen, color="blue", r=5)
    f.label(ideal, f"(u, v) = ({ideal[0]:g}, {ideal[1]:g})", "green", offset=(14, 0), anchor="start")
    f.label((ideal[0], seen[1]), f"(u_d, v_d) = ({seen[0]:g}, {seen[1]:g})", "blue", offset=(14, 0), anchor="start")
    return f
