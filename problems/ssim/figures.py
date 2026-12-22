"""Figure of ssim (D-020, D-022). The problem has no variants: the function gets p = None.

`same_error` shows a small picture of its own, `_scene`, and three damaged copies: brighter by a constant,
blurred, and with noise. The constant and the noise are scaled so that all three have the mean squared
error of the blurred one. The SSIM under each is that of the page: 7 x 7 windows, valid positions only.
The picture is mostly flat sky on purpose: noise costs the most SSIM where the original is flat. On a
picture full of detail the noisy copy scores above the blurred one, which is not how the eye sees them.
The pixels are drawn in their own greys, black 0 and white 1; no copy leaves that range.
"""
import math
import random

from draw import canvas, rgb, row

K = 7  # the side of the window
C1, C2 = 0.01 ** 2, 0.03 ** 2

# The words drawn inside the figure, by the page's language (D-021); MSE and SSIM stay as they are.
WORDS = {
    "en": {"original": "original", "brighter": "brighter", "blur": "blurred", "noise": "noisy"},
    "vi": {"original": "ảnh gốc", "brighter": "sáng hơn", "blur": "mờ", "noise": "nhiễu"},
}


def _scene():
    """A house with two windows and a door, under a pale sky: rows of grey levels in 0..1."""
    picture = ["ssssssssssssssssssssssssssss",
               "ssssssssssssssssssssssssssss",
               "ssssssssssssssssssssssssssss",
               "ssssssssssssssssssssssssssss",
               "ssssssssssssssssssssssssssss",
               "ssssssssssssssssssssssssssss",
               "ssssssssssssssssssssssssssss",
               "ssssssssssssssssssssssssssss",
               "sssssssrrrrsssssssssssssssss",
               "ssssssrrrrrrssssssssssssssss",
               "sssssrrrrrrrrsssssssssssssss",
               "ssssrrrrrrrrrrssssssssssssss",
               "ssssswwwwwwwwsssssssssssssss",
               "ssssswdwwwwdwsssssssssssssss",
               "ssssswwwwwwwwsssssssssssssss",
               "ssssswwwddwwwsssssssssssssss",
               "gggggwwwddwwwggggggggggggggg",
               "gggggwwwddwwwggggggggggggggg",
               "gggggggggggggggggggggggggggg",
               "gggggggggggggggggggggggggggg",
               "gggggggggggggggggggggggggggg"]
    level = {"s": 0.62, "r": 0.3, "d": 0.2, "w": 0.8, "g": 0.45}
    return [[level[c] for c in line] for line in picture]


def _blur(image):
    """Every pixel becomes the mean of the 3 x 3 pixels around it, those outside the image left out."""
    h, w = len(image), len(image[0])

    def mean(i, j):
        near = [image[y][x] for y in range(max(0, i - 1), min(h, i + 2)) for x in range(max(0, j - 1), min(w, j + 2))]
        return sum(near) / len(near)

    return [[mean(i, j) for j in range(w)] for i in range(h)]


def _mse(a, b):
    d = [(x - y) ** 2 for r, s in zip(a, b) for x, y in zip(r, s)]
    return sum(d) / len(d)


def _ssim(a, b):
    """The page's formula, one window after the other."""
    values = []
    for i in range(len(a) - K + 1):
        for j in range(len(a[0]) - K + 1):
            x = [v for line in a[i:i + K] for v in line[j:j + K]]
            y = [v for line in b[i:i + K] for v in line[j:j + K]]
            n = K * K
            mx, my = sum(x) / n, sum(y) / n
            vx, vy = sum((v - mx) ** 2 for v in x) / n, sum((v - my) ** 2 for v in y) / n
            cov = sum((u - mx) * (v - my) for u, v in zip(x, y)) / n
            values.append((2 * mx * my + C1) * (2 * cov + C2) / ((mx * mx + my * my + C1) * (vx + vy + C2)))
    return sum(values) / len(values)


def _copies():
    """The picture, and the three copies with one mean squared error."""
    image = _scene()
    blurred = _blur(image)
    step = math.sqrt(_mse(image, blurred))
    rng = random.Random(2)
    noise = [[rng.uniform(-1, 1) for _ in line] for line in image]
    scale = step / math.sqrt(_mse(noise, [[0] * len(line) for line in noise]))
    return {"original": image,
            "brighter": [[v + step for v in line] for line in image],
            "blur": blurred,
            "noise": [[v + scale * n for v, n in zip(line, ns)] for line, ns in zip(image, noise)]}


def _photo(image, title, cell=6):
    """The picture in its own greys under its title, in a thin frame; equal neighbours in a row are one shape."""
    w, h, top = len(image[0]) * cell, len(image) * cell, 24
    f = canvas(w + 4, top + h + 4)
    f.note((2 + w / 2, 11), title, "ink")
    for i, line in enumerate(image):
        fills, j = [rgb([v] * 3) for v in line], 0
        while j < len(line):
            end = j + 1
            while end < len(line) and fills[end] == fills[j]:
                end += 1
            # a hair larger than the cells, so that no seam shows between two of them
            x0, x1, y0 = 2 + j * cell, min(2 + end * cell + 0.4, 2 + w), top + i * cell
            y1 = min(y0 + cell + 0.4, top + h)
            f.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fills[j], opacity=1, stroke=False)
            j = end
    f.polygon([(2, top), (2 + w, top), (2 + w, top + h), (2, top + h)], "gray", opacity=0, width=1)
    return f


def same_error(p, lang="en"):
    """The original and its three copies, each with its mean squared error and its SSIM."""
    copies = _copies()
    image = copies["original"]
    return row(*[_photo(copy, WORDS[lang][name]) for name, copy in copies.items()], gap=18,
               captions=[f"MSE {_mse(image, copy):.3f}, SSIM {_ssim(image, copy):.2f}" if copy is not image else
                         "MSE 0, SSIM 1" for copy in copies.values()])
