"""The figure of count-coins (D-020, D-022). The problem has no variants: the function gets p = None.

`one_row` shows one picture of H x W pixels, a size the tests may have, made as gen.py describes its
images: COINS, CRUMBS, a table that is brighter on the right, and noise. Under it, on the same columns,
stands the brightness of the pixels of ROW.

One colour for one role: blue is a coin, orange a crumb, gray the table, the purple dashes the row whose
brightness is drawn.
"""
import base64
import random

import numpy as np

import visual
from draw import canvas

H, W = 128, 176
COINS = [(34, 44, 15, 0.88), (92, 28, 11, 0.80), (140, 50, 18, 0.84), (66, 96, 19, 0.78), (118, 106, 9, 0.86)]  # x, y, radius, brightness
CRUMBS = [(84, 46, 2, 0.84), (22, 108, 2, 0.80), (104, 78, 2, 0.88), (158, 96, 1, 0.86)]  # x, y, half side, brightness
ROW = 46     # crosses the first coin, the first crumb and the third coin
NOISE = 0.04

WORDS = {
    "en": {"coin": "coin", "crumb": "crumb", "table": "table", "bright": "brightness"},
    "vi": {"coin": "đồng xu", "crumb": "vụn bánh", "table": "mặt bàn", "bright": "độ sáng"},
}


def _shapes():
    """One boolean picture per coin, then one per crumb."""
    y, x = np.mgrid[0:H, 0:W]
    return ([(x - cx) ** 2 + (y - cy) ** 2 <= r * r for cx, cy, r, _ in COINS]
            + [(abs(x - cx + 0.5) < s) & (abs(y - cy + 0.5) < s) for cx, cy, s, _ in CRUMBS])


def _picture():
    y, x = np.mgrid[0:H, 0:W]
    img = 0.25 + 0.12 * ((x / W - 0.5) - 0.3 * (y / H - 0.5))
    shapes = _shapes()
    for (cx, cy, r, v), shape in zip(COINS, shapes):
        img = np.where(shape, v - 0.1 * ((x - cx) ** 2 + (y - cy) ** 2) / r ** 2, img)
    for (_, _, _, v), shape in zip(CRUMBS, shapes[len(COINS):]):
        img = np.where(shape, v, img)
    rng = random.Random(7)
    return np.clip(img + np.array([[rng.gauss(0, NOISE) for _ in range(W)] for _ in range(H)]), 0, 1)


def _photo(f, img, at, scale):
    """Grey pixels as one embedded picture: as shapes, 20 000 pixels would be too many."""
    grey = np.round(255 * img).astype(np.uint8)
    data = base64.b64encode(visual.png(grey)).decode()
    h, w = img.shape
    f._add(0, f'<image x="{at[0]}" y="{at[1]}" width="{w * scale:.1f}" height="{h * scale:.1f}" '
              f'preserveAspectRatio="none" style="image-rendering:pixelated" href="data:image/png;base64,{data}"/>')


SCALE, LEFT = 2.8, 34  # pixels of the page per pixel of the picture, and where its left edge stands


def one_row(p, lang="en"):
    """The picture with ROW dashed, and under it the brightness of every pixel of ROW."""
    words, img = WORDS[lang], _picture()
    top, tall = 4, 110
    base = top + H * SCALE + 36 + tall  # where brightness 0 stands
    f = canvas(W * SCALE + 2 * LEFT, base + 10)
    _photo(f, img, (LEFT, top), SCALE)
    a, b = (LEFT - 14, top + (ROW + 0.5) * SCALE), (LEFT + W * SCALE + 14, top + (ROW + 0.5) * SCALE)
    f.segment(a, b, "#ffffff", width=2.6)
    f.segment(a, b, "purple", width=1.5, dashed=True)

    x = lambda c: LEFT + (c + 0.5) * SCALE
    y = lambda v: base - v * tall
    for v in (0, 1):
        f.segment((LEFT, y(v)), (LEFT + W * SCALE, y(v)), "gray" if v == 0 else "light", width=1)
        f.note((LEFT - 8, y(v)), str(v), anchor="end")
    f.note((LEFT, y(1) - 12), words["bright"], anchor="start")
    things = []  # what ROW crosses, with its first and last pixel on that row
    for k, shape in enumerate(_shapes()):
        on = np.flatnonzero(shape[ROW])
        if len(on):
            things.append(("coin", "blue", on[0], on[-1]) if k < len(COINS) else ("crumb", "orange", on[0], on[-1]))
    inside = lambda c: next((colour for _, colour, a, b in things if a <= c <= b), "gray")
    for c in range(W - 1):
        a, b = inside(c), inside(c + 1)
        f.segment((x(c), y(img[ROW, c])), (x(c + 1), y(img[ROW, c + 1])), a if a != "gray" else b, width=1.6)
    for name, colour, a, b in things:
        f.note((x((a + b) / 2), y(1) - 12), words[name], colour)
    f.note((x(64), y(0.25) - 22), words["table"])
    return f
