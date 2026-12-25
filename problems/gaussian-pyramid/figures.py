"""The figure of gaussian-pyramid (D-020, D-022). The problem has no variants: the function gets p = None.

`halved` shows fine stripes, and the two small images they become: with every second pixel kept as it is, and
with the page's blur before that. Every pixel is computed. The small images are drawn as large as the first
one, so that a stripe can be compared across the three. The subject is brightness, so the pixels are the data.
"""
import base64

import numpy as np

import visual
from draw import canvas, row

N, CELL = 36, 6           # the image, and a pixel of it on the page
ACROSS, DOWN = 0.4, 0.05  # stripes per pixel: one every 2.5 columns; a halved image holds at most one every 4

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {"en": {"image": "fine stripes", "bare": "halved without a blur", "blurred": "blurred, then halved"},
         "vi": {"image": "sọc mịn", "bare": "giảm nửa, không làm mờ", "blurred": "làm mờ rồi giảm nửa"}}


def _blur(img):
    """The blur of the page: (1, 4, 6, 4, 1) / 16 along the rows, then the columns, borders reflected."""
    kernel = np.array([1, 4, 6, 4, 1]) / 16
    for axis in (1, 0):
        padded = np.pad(img, [(2, 2) if a == axis else (0, 0) for a in (0, 1)], mode="reflect")
        img = np.apply_along_axis(np.convolve, axis, padded, kernel, "valid")
    return img


def _panel(img):
    """Brightness from 0, black, to 1, white, as one embedded picture of N * CELL page pixels."""
    side = N * CELL
    data = base64.b64encode(visual.png(np.round(255 * img).astype(np.uint8))).decode()
    f = canvas(side + 2, side + 2)
    f._add(0, f'<image x="1" y="1" width="{side}" height="{side}" preserveAspectRatio="none" '
              f'style="image-rendering:pixelated" href="data:image/png;base64,{data}"/>')
    f.polygon([(1, 1), (side + 1, 1), (side + 1, side + 1), (1, side + 1)], "gray", opacity=0, width=1)
    return f


def halved(p, lang="en"):
    """The stripes, every second pixel of them, and every second pixel of their blur."""
    y, x = np.mgrid[:N, :N]
    image = 0.5 + 0.5 * np.cos(2 * np.pi * (ACROSS * x + DOWN * y))
    words, half = WORDS[lang], N // 2
    return row(_panel(image), _panel(image[::2, ::2]), _panel(_blur(image)[::2, ::2]), gap=24,
               captions=[f"{words['image']}, {N} × {N}", f"{words['bare']}, {half} × {half}", f"{words['blurred']}, {half} × {half}"])
