"""The figure of median-filter (D-020, D-022). The problem has no variants: the function gets p = None.

A dark and a bright side with one salt pixel next to the edge, then the image after a mean filter and after a
median filter, r = 1, borders replicated. Below, the nine values of one window in order: the salt pixel stands
at the end, the middle value (green) is what the pixel becomes. A cell is shaded by its value,
white from 160 up, so that the small steps the mean makes can be seen.
"""
from draw import canvas, grey

DARK, BRIGHT, SALT = 20, 110, 245  # every mean of nine of them is a whole number
H, W, EDGE = 5, 6, 4               # the bright side starts at column EDGE
SALT_AT, PIXEL = (2, 2), (2, 3)    # the salt pixel, and the pixel whose window is shown (y, x)

CELL, GAP, SIDE, TOP = 36, 40, 6, 30  # a cell; between two images; the margin; the room for the names
STRIP = 30                            # from the images to the sorted values

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"image": "image", "mean": "after a mean filter", "median": "after a median filter",
           "sorted": "the window, sorted", "middle": "median"},
    "vi": {"image": "ảnh", "mean": "sau bộ lọc trung bình", "median": "sau bộ lọc trung vị",
           "sorted": "cửa sổ, đã sắp xếp", "middle": "trung vị"},
}


def _window(image, y, x):
    """The nine values around (y, x), in order; outside the image, those of the nearest border pixel."""
    clip = lambda v, n: min(max(v, 0), n - 1)
    return sorted(image[clip(y + i, H)][clip(x + j, W)] for i in (-1, 0, 1) for j in (-1, 0, 1))


def _shades(values):
    return {(i, j): grey(v, 160, dark=120) for i, line in enumerate(values) for j, v in enumerate(line)}


def one_salt_pixel(p, lang="en"):
    """The image, its mean and its median, and one window sorted."""
    words = WORDS[lang]
    image = [[SALT if (y, x) == SALT_AT else BRIGHT if x >= EDGE else DARK for x in range(W)] for y in range(H)]
    mean = [[sum(_window(image, y, x)) // 9 for x in range(W)] for y in range(H)]
    median = [[_window(image, y, x)[4] for x in range(W)] for y in range(H)]

    wide, low = W * CELL, TOP + H * CELL + STRIP
    f = canvas(2 * SIDE + 3 * wide + 2 * GAP, low + CELL + 24)
    y, x = PIXEL
    for k, (name, values) in enumerate((("image", image), ("mean", mean), ("median", median))):
        left = SIDE + k * (wide + GAP)
        outline = ((y - 1, x - 1), (y + 1, x + 1), "blue") if name == "image" else (PIXEL, PIXEL, "green") if name == "median" else None
        f.matrix(values, at=(left, TOP), cell=CELL, brackets=False, fills=_shades(values), shade=1, outline=outline)
        f.note((left + wide / 2, TOP - 14), words[name], "ink")

    values = [_window(image, y, x)]
    left = SIDE + (3 * wide + 2 * GAP - 9 * CELL) / 2
    f.matrix(values, at=(left, low), cell=CELL, brackets=False, fills=_shades(values), shade=1, outline=((0, 4), (0, 4), "green"))
    f.note((left - 12, low + CELL / 2), words["sorted"], "blue", anchor="end")
    f.note((left + 4.5 * CELL, low + CELL + 13), words["middle"], "green")
    return f
