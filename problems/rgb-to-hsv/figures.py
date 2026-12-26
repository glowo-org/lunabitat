"""The figure of rgb-to-hsv (D-020, D-022). The problem has no variants: the function gets p = None.

Left, the hue circle with the five colours of the Example and one more green: the angle is the hue, the
distance from the centre the saturation. Right, that green in light and in shade, its RGB and its HSV: what
the shade changes stands on gray. The subject is colour, so the lines are ink and gray.
"""
import colorsys
import math

from draw import canvas, rgb

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"light": "in light", "shade": "in shade", "grey": "grey"},
    "vi": {"light": "ngoài sáng", "shade": "bóng râm", "grey": "xám"},
}

EXAMPLE = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0.5, 0.5, 0.5)]
GREEN = (0.4, 0.8, 0.2)  # hue 100, saturation 0.75, value 0.8

CENTRE, R, BAND = (136, 128), 92, 12  # the circle: its middle, where the saturation is 1, the ring's width
TABLE, COLUMN = 392, 46               # the middle of the first column of numbers, and a column
GAP = 24                              # between RGB and HSV
ROWS, SIZE = (100, 160), 40           # the middle of each row, and a swatch


def hsv(c):
    """Hue in degrees, saturation and value: colorsys has the page's formulas, with the hue from 0 to 1."""
    h, s, v = colorsys.rgb_to_hsv(*c)
    return 360 * h, s, v


def at(hue, r):
    a = math.radians(hue)
    return CENTRE[0] + r * math.cos(a), CENTRE[1] - r * math.sin(a)


def light_and_shade(p, lang="en"):
    """The colours on the hue circle, and one of them in light and in shade."""
    f, w = canvas(680, 256), WORDS[lang]

    for a in range(0, 360, 4):  # each piece runs a little under the next, so no white line shows between them
        b = a + 4.5
        piece = [at(a, R - BAND / 2), at(b, R - BAND / 2), at(b, R + BAND / 2), at(a, R + BAND / 2)]
        f.polygon(piece, rgb(colorsys.hsv_to_rgb((a + 2) / 360, 1, 1)), opacity=1, stroke=False)

    def dot(c, r=7):
        h, s, _ = hsv(c)
        x, y = at(h, s * R)
        f.ellipse((x, y), (r, 0), (0, r), rgb(c), opacity=1, width=0)
        f.ellipse((x, y), (r, 0), (0, r), "ink", opacity=0, width=1.6)
        return x, y

    hue, saturation, _ = hsv(GREEN)
    f.segment(CENTRE, at(hue, saturation * R - 7), "ink", width=1.4)
    for c in EXAMPLE:
        x, y = dot(c)
        h, s, _ = hsv(c)
        if s:
            f.label(at(h, R + 28), f"{h:.0f}°", upright=True)
        else:
            f.note((x, y + 19), w["grey"], "ink")
    x, y = dot(GREEN)
    f.label((x + 13, y), f"{hue:.0f}°", anchor="start", upright=True)

    shade = tuple(v / 2 for v in GREEN)
    columns = [TABLE + k * COLUMN + (GAP if k > 2 else 0) for k in range(6)]
    for x, name in zip(columns, "RGBHSV"):
        f.label((x, ROWS[0] - 40), name)
    lit = [*GREEN, *hsv(GREEN)]
    for y, name, c in zip(ROWS, ("light", "shade"), (GREEN, shade)):
        f.swatch((TABLE - 78, y - SIZE / 2), SIZE, rgb(c))
        f.note((TABLE - 88, y), w[name], "ink", anchor="end")
        for k, (x, v, before) in enumerate(zip(columns, [*c, *hsv(c)], lit)):
            if abs(v - before) > 1e-9:
                f.polygon([(x - 19, y - 14), (x + 19, y - 14), (x + 19, y + 14), (x - 19, y + 14)], "gray", opacity=0.2, stroke=False)
            f.label((x, y), f"{v:.0f}°" if k == 3 else f"{round(v, 2):g}", upright=True)
    return f
