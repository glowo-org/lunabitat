"""The figure of otsu-threshold (D-020, D-022). The problem has no variants: the function gets p = None.

`two_hills` shows the histogram of a made-up image, a large dark background and smaller bright objects, and
under it, on the same levels, the between-class variance of every threshold (purple). The best threshold
(green) cuts the histogram into class 0 (blue) and class 1 (orange); the triangles are the two means.
"""
import math
import random

from draw import canvas

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {"en": "class", "vi": "lớp"}

# The hills: (level of the top, spread, height)
HILLS = [(84, 21, 100), (164, 23, 48)]


def _histogram():
    """256 counts: two hills that overlap a little, not quite smooth, as in a real image."""
    rng = random.Random(4)
    return [round(sum(h * math.exp(-((v - m) / s) ** 2 / 2) for m, s, h in HILLS) * rng.uniform(0.88, 1.12))
            for v in range(256)]


def _split(hist, t):
    """The fractions and the means of the classes for the threshold t, as the statement defines them; None
    when a class is empty."""
    n = sum(hist)
    low, high = sum(hist[:t + 1]), sum(hist[t + 1:])
    if not low or not high:
        return None
    return (low / n, high / n, sum(v * hist[v] for v in range(t + 1)) / low,
            sum(v * hist[v] for v in range(t + 1, 256)) / high)


def _score(hist, t):
    parts = _split(hist, t)
    return parts[0] * parts[1] * (parts[2] - parts[3]) ** 2 if parts else 0


def two_hills(p, lang="en"):
    """The histogram in two colours, the variance of every threshold under it, the best threshold through both."""
    hist = _histogram()
    scores = [_score(hist, t) for t in range(256)]
    best = max(range(256), key=scores.__getitem__)
    _, _, mean0, mean1 = _split(hist, best)

    step, left, tall, rise = 2, 14, 120, 110  # pixels per level; the heights of the histogram and of the curve
    base = 34 + tall            # the foot of the histogram
    foot = base + 44 + rise     # the foot of the curve
    f = canvas(256 * step + 2 * left, foot + 26)
    x = lambda v: left + v * step  # the left side of the bar of level v
    cut = x(best + 1)              # the threshold's own level is still in class 0

    for v, count in enumerate(hist):
        if count:
            top = base - count / max(hist) * tall
            f.polygon([(x(v), top), (x(v + 1), top), (x(v + 1), base), (x(v), base)],
                      "blue" if v <= best else "orange", opacity=0.6, stroke=False)
    for level, name, color in ((mean0, "0", "blue"), (mean1, "1", "orange")):
        at = x(level + 0.5)
        f.polygon([(at, base + 2), (at - 5, base + 11), (at + 5, base + 11)], color, opacity=1, stroke=False)
        f.label((at, base + 21), rf"\mu_{name}", color)
        f.note((at, 14), f"{WORDS[lang]} {name}", color)

    spot = lambda t: (x(t + 1), foot - scores[t] / scores[best] * rise)
    for t in range(255):
        f.segment(spot(t), spot(t + 1), "purple", width=2)
    f.label((x(26), foot - rise * 0.62), r"\sigma_b^2(t)", "purple")

    f.segment((cut, 14), (cut, foot), "green", width=1.6, dashed=True)
    f.point(spot(best), color="green", r=4.5)
    f.label((cut + 9, foot - 16), f"t = {best}", "green", anchor="start")
    for y in (base, foot):
        f.segment((left, y), (x(256), y), "gray", width=1.2)
    for v in (0, 64, 128, 192, 255):
        f.segment((x(v + 0.5), foot), (x(v + 0.5), foot + 4), "gray", width=1)
        f.note((x(v + 0.5), foot + 14), str(v))
    return f
