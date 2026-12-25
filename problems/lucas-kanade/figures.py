"""The figure of lucas-kanade (D-020, D-022). The problem has no variants: the function gets p = None.

Each square is what one small window shows: gray is the shape after the motion, the dashed line its outline
before. Blue and orange are two motions (u, v) in pixels, y down, the same two on the edge and on the corner.
"""
from draw import canvas

SIDE = 3  # the window is 3 x 3 pixels (r = 1), drawn to scale with the motions
MOTIONS = [((0.5, 0), "blue"), ((0.5, -1), "orange")]

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {"en": {"edge": "edge", "corner": "corner"}, "vi": {"edge": "cạnh", "corner": "góc"}}


def _window(f, left, top, size, corner, motion, color):
    """The window on a shape that fills the left side (an edge) or the lower left (a corner)."""
    unit = size / SIDE
    u, v = motion
    x, y = 1.2, 1.7  # the corner, or a point of the edge, before the motion

    def spot(a, b):
        return left + a * unit, top + b * unit

    def outline(a, b):
        """The border of the shape inside the window when its corner is at (a, b)."""
        return [(0, b), (a, b), (a, SIDE)] if corner else [(a, 0), (a, SIDE)]

    after = outline(x + u, y + v)
    f.polygon([spot(*q) for q in after + ([(0, SIDE)] if corner else [(0, SIDE), (0, 0)])], color="#b6bcc6", opacity=1, stroke=False)
    before = outline(x, y)
    for a, b in zip(before, before[1:]):
        f.segment(spot(*a), spot(*b), "ink", width=1.6, dashed=True)
    f.polygon([spot(0, 0), spot(SIDE, 0), spot(SIDE, SIDE), spot(0, SIDE)], color="purple", opacity=0, width=2.4)
    f.arrow(spot(x, y), spot(x + u, y + v), color, width=2.6)
    f.point(spot(x, y), color=color, r=3.4)
    f.label((left + size / 2, top + size + 20), f"(u, v) = ({u:g}, {v:g})".replace("-", "−"), color)


def aperture(p, lang="en"):
    """An edge and a corner through a small window, each after the same two motions."""
    size, gap, top = 138, 34, 30
    f, w = canvas(676, 200), WORDS[lang]
    for corner, left, word, sign in [(False, 6, w["edge"], "="), (True, 360, w["corner"], "≠")]:
        for i, (motion, color) in enumerate(MOTIONS):
            _window(f, left + i * (size + gap), top, size, corner, motion, color)
        middle = left + size + gap / 2
        f.label((middle, 12), word, upright=True)
        f.label((middle, top + size / 2), sign, upright=True)
    return f
