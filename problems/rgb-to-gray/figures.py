"""The figure of rgb-to-gray (D-020, D-022). The problem has no variants: the function gets p = None.

One row per colour: the colour, its weighted channels end to end as one bar, the grey they add up to,
and the grey of a plain mean. The subject is colour, so the lines are ink and gray, and red, green and
blue are the channels themselves. A bar runs on the scale of the greys: its full track is 255.
"""
from draw import canvas, rgb

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"sum": "$0.299 R + 0.587 G + 0.114 B$", "mean": "plain mean"},
    "vi": {"sum": "$0.299 R + 0.587 G + 0.114 B$", "mean": "trung bình cộng"},
}

WEIGHTS = (299, 587, 114)
CHANNELS = ("#e5484d", "#30a46c", "#3e63dd")  # red, green and blue, light enough for ink on them
COLOURS = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (200, 100, 240)]  # the Example, and a mixed one: mean 180

SIZE, STEP, TOP = 34, 48, 34     # a swatch, a row, the first row
BAR, LONG = 176, 306             # where the bars start, and 255 on their scale
GREY, MEAN = 526, 626            # the two columns of greys


def weights(p, lang="en"):
    """Three pure colours and a mixed one: the weighted channels as a bar, their sum and the plain mean as greys."""
    f, w = canvas(692, TOP + STEP * len(COLOURS)), WORDS[lang]
    f.note((SIZE / 2 + 78, 14), "$R, G, B$", "ink")
    f.note((BAR + LONG / 2, 14), w["sum"], "ink")
    f.note((GREY + SIZE / 2, 14), "$Y$", "ink")
    f.note((MEAN + SIZE / 2, 14), w["mean"], "ink")

    def grey(x, y, v):
        f.swatch((x, y), SIZE, rgb([v] * 3, 255))
        f.label((x - 8, y + SIZE / 2), str(v), anchor="end", upright=True)

    for k, colour in enumerate(COLOURS):
        y = TOP + k * STEP
        f.swatch((4, y), SIZE, rgb(colour, 255))
        f.label((SIZE / 2 + 78, y + SIZE / 2), ", ".join(map(str, colour)), upright=True)
        low, high = y + 6, y + SIZE - 6
        x = BAR
        for part, fill in zip((c * v / 1000 for c, v in zip(WEIGHTS, colour)), CHANNELS):
            if part:
                end = x + part / 255 * LONG
                f.polygon([(x, low), (end, low), (end, high), (x, high)], fill, opacity=1, stroke=False)
                x = end
        f.polygon([(BAR, low), (BAR + LONG, low), (BAR + LONG, high), (BAR, high)], "gray", opacity=0, width=1)
        grey(GREY, y, (sum(c * v for c, v in zip(WEIGHTS, colour)) + 500) // 1000)
        grey(MEAN, y, round(sum(colour) / 3))
    return f
