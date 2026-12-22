"""The figure of image-shift (D-020, D-022). The problem has no variants: the function gets p = None.

`peak` shows two noisy photos of one scene of its own, a town at night, SHIFT apart, and beside them the
map of phase correlation, computed from them with the formula of the page. SHIFT has one negative part, so
the peak also shows how the map wraps round.

One colour for one role: orange frames the moon, the same point in both photos; green frames the peak.
"""
import base64

import numpy as np

import visual
from draw import canvas, row

H, W = 60, 80
SHIFT = (8, -14)  # (d_y, d_x)
MOON = (18, 26)   # its centre in a: row, column
NOISE = 0.06
SCALE = 3         # pixels of the page per pixel of a photo

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"moon": "moon", "at": "at", "map": "the map", "peak": "peak"},
    "vi": {"moon": "mặt trăng", "at": "ở", "map": "bản đồ", "peak": "đỉnh"},
}


def _town(rng, h, w, moon):
    """Stars, a moon and houses with lit windows: h x w values in [0, 1]."""
    y, x = np.mgrid[0:h, 0:w]
    img = 0.10 + 0.14 * y / h
    stars = rng.random((h, w)) < 0.02
    img = np.where(stars, rng.uniform(0.4, 0.8, (h, w)), img)
    img = np.where((y - moon[0]) ** 2 + (x - moon[1]) ** 2 <= 4.5 ** 2, 0.95, img)
    left = 0
    while left < w:
        wide, top = int(rng.integers(9, 17)), int(rng.integers(h // 2, h - 14))
        house = img[top:, left:left + wide]
        house[:] = rng.uniform(0.28, 0.5)
        for i in range(3, house.shape[0] - 2, 5):
            for j in range(2, house.shape[1] - 2, 4):
                house[i:i + 2, j:j + 2] = 0.85 if rng.random() < 0.45 else 0.12
        left += wide
    return img


def _photos():
    """a and b, cut from one larger scene so that b[y, x] = a[y + d_y, x + d_x], each with its own noise."""
    rng = np.random.default_rng(5)
    (dy, dx), oy, ox = SHIFT, max(0, -SHIFT[0]), max(0, -SHIFT[1])  # a starts at (oy, ox) of the scene
    scene = _town(rng, H + abs(dy), W + abs(dx), (MOON[0] + oy, MOON[1] + ox))
    cut = lambda y, x: np.clip(scene[y:y + H, x:x + W] + rng.normal(0, NOISE, (H, W)), 0, 1)
    return cut(oy, ox), cut(oy + dy, ox + dx)


def _map(a, b):
    """Phase correlation, as on the page."""
    cross = np.fft.fft2(a) * np.conj(np.fft.fft2(b))
    return np.real(np.fft.ifft2(cross / np.abs(cross)))


def _panel(img, at, half, colour):
    """An image in greys, 0 black and 1 white, with a square frame round the pixel `at`
    (row, column), `half` wide on each side of it."""
    f = canvas(W * SCALE + 4, H * SCALE + 4)
    data = base64.b64encode(visual.png(np.round(255 * np.clip(img, 0, 1)).astype(np.uint8))).decode()
    f._add(0, f'<image x="2" y="2" width="{W * SCALE}" height="{H * SCALE}" preserveAspectRatio="none" '
              f'style="image-rendering:pixelated" href="data:image/png;base64,{data}"/>')
    x, y = 2 + (at[1] + 0.5) * SCALE, 2 + (at[0] + 0.5) * SCALE
    f.polygon([(x - half, y - half), (x + half, y - half), (x + half, y + half), (x - half, y + half)], colour,
              opacity=0, width=2)
    return f


def peak(p, lang="en"):
    words = WORDS[lang]
    a, b = _photos()
    r = _map(a, b)
    top = tuple(int(k) for k in np.unravel_index(np.argmax(r), r.shape))
    moon = MOON[0] - SHIFT[0], MOON[1] - SHIFT[1]  # where b shows it
    return row(_panel(a, MOON, 19, "orange"), _panel(b, moon, 19, "orange"), _panel(r / r.max(), top, 10, "green"),
               gap=14, captions=[f"$a$: {words['moon']} {words['at']} $[{MOON[0]}, {MOON[1]}]$",
                                 f"$b$: {words['moon']} {words['at']} $[{moon[0]}, {moon[1]}]$",
                                 f"{words['map']} $r$: {words['peak']} {words['at']} $[{top[0]}, {top[1]}]$"])
