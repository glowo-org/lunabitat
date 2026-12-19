"""Figures of count-coins (D-020). The problem has no variants: every function gets p = None.

All three show one picture of H x W pixels, a size the tests may have, made as gen.py describes its
images: COINS, CRUMBS, a table that is brighter on the right, and noise. Its mask and pieces are drawn
from the shapes themselves, so nothing here says how a mask was made, or which size is too small.

One colour for one role: blue is a coin, orange a crumb, gray the table, the purple dashes the row whose
brightness is drawn. In `mask_and_pieces` the colours only tell the pieces apart.
"""
import base64
import random

import numpy as np

import visual
from draw import canvas, row

H, W = 128, 176
COINS = [(34, 44, 15, 0.88), (92, 28, 11, 0.80), (140, 50, 18, 0.84), (66, 96, 19, 0.78), (118, 106, 9, 0.86)]  # x, y, radius, brightness
CRUMBS = [(84, 46, 2, 0.84), (22, 108, 2, 0.80), (104, 78, 2, 0.88), (158, 96, 1, 0.86)]  # x, y, half side, brightness
ROW = 46     # crosses the first coin, the first crumb and the third coin
NOISE = 0.04

WORDS = {
    "en": {"coin": "coin", "crumb": "crumb", "table": "table", "light": "the table gets brighter",
           "bright": "brightness", "mask": "the mask", "pieces": "its connected pieces"},
    "vi": {"coin": "đồng xu", "crumb": "vụn bánh", "table": "mặt bàn", "light": "mặt bàn sáng dần",
           "bright": "độ sáng", "mask": "mặt nạ", "pieces": "các cụm liền nhau của nó"},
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


SCALE, LEFT = 3.2, 34  # pixels of the page per pixel of the picture, and where its left edge stands


def _dashes(f, y):
    """The chosen row, sticking out of the picture on both sides."""
    a, b = (LEFT - 14, y), (LEFT + W * SCALE + 14, y)
    f.segment(a, b, "#ffffff", width=2.6)
    f.segment(a, b, "purple", width=1.5, dashed=True)


# ---- the picture

def table(p, lang="en"):
    words = WORDS[lang]
    top = 30
    f = canvas(W * SCALE + 2 * LEFT, H * SCALE + top + 30)
    _photo(f, _picture(), (LEFT, top), SCALE)
    at = lambda x, y: (LEFT + x * SCALE, top + y * SCALE)
    _dashes(f, at(0, ROW + 0.5)[1])

    def name(x, y, edge, text, colour, side):
        tip, start = at(x, y), (at(x, 0)[0], edge)
        f.arrow(start, tip, "#ffffff", width=5)
        f.arrow(start, tip, colour, width=2)
        f.note(start, text, colour, offset=(0, 10 * side))
    bottom = top + H * SCALE
    cx, cy, r, _ = COINS[1]
    name(cx + 0.5, cy - r - 1, top - 8, words["coin"], "blue", -1)
    cx, cy, s, _ = CRUMBS[1]
    name(cx, cy + s + 1, bottom + 8, words["crumb"], "orange", 1)
    end = at(W, 0)[0]
    f.arrow((end - 60, bottom + 18), (end, bottom + 18), "gray", width=1.6)
    f.note((end - 68, bottom + 18), words["light"], anchor="end")
    return f


# ---- the brightness along one row

def brightness_along_row(p, lang="en"):
    """A strip of the picture around ROW, and under it the brightness of every pixel of ROW."""
    words, img = WORDS[lang], _picture()
    reach, top, tall = 10, 6, 150
    base = top + (2 * reach + 1) * SCALE + 34 + tall  # where brightness 0 stands
    f = canvas(W * SCALE + 2 * LEFT, base + 14)
    _photo(f, img[ROW - reach:ROW + reach + 1], (LEFT, top), SCALE)
    _dashes(f, top + (reach + 0.5) * SCALE)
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
    f.note((x(64), y(0.25) - 24), words["table"])
    return f


# ---- the mask and its pieces

def mask_and_pieces(p, lang="en"):
    """Left: the bright pixels in white. Right: every connected piece in a colour of its own, numbered
    in the order of their first pixels, row by row."""
    words, scale = WORDS[lang], 1.72
    # no orange (a crumb in the other figures) and no purple (the row); blue only on piece 1, a coin
    colours = ["#60a5fa", "#facc15", "#4ade80", "#be185d", "#dc2626", "#2dd4bf", "#854d0e", "#f9a8d4", "#4d7c0f"]
    shapes = sorted(_shapes(), key=lambda s: int(np.argmax(s)))
    panels = []
    for numbered in (False, True):
        f = canvas(W * scale, H * scale)
        f.polygon([(0, 0), (W * scale, 0), (W * scale, H * scale), (0, H * scale)], "#e5e7eb" if numbered else "ink", opacity=1,
                  stroke=False)
        for k, shape in enumerate(shapes):
            fill = colours[k] if numbered else "#ffffff"
            left, right = [], []  # the outline: every shape is one run of pixels on each of its rows
            for i in np.flatnonzero(shape.any(axis=1)):
                js = np.flatnonzero(shape[i])
                for y in (i * scale, (i + 1) * scale):
                    left.append((js[0] * scale, y))
                    right.append(((js[-1] + 1) * scale, y))
            f.polygon(left + right[::-1], fill, opacity=1, stroke=False)
            if numbered:
                ys, xs = np.nonzero(shape)
                small = len(ys) < 50
                f.note(((xs.mean() + 0.5) * scale, (ys.mean() + 0.5) * scale), str(k + 1), "ink",
                       offset=(13, 0) if small else (0, 0))
        panels.append(f)
    return row(*panels, gap=24, captions=[words["mask"], words["pieces"]])
