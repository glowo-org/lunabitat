"""Six pictures of cloth on a table, drawn so that it is known how each must come out four times smaller.

Every side lies on the grid of the small pixels, so a small pixel lies wholly on one thing: a plain colour, or a
striped cloth whose stripes are finer than it. A striped cloth must come out in one gray, its dark and its light
colour each by its share; everything else must keep the gray it has.
"""
import numpy as np

LUMA = np.array([0.299, 0.587, 0.114])
CELL = 16  # small pixels from one piece of cloth to the next
FACTOR = 4

# Stripes: how many of their waves pass from one small pixel to the next, up and down and across, and the dark
# shares. These whole numbers alone would give a false gray without stripes; a small shift, in waves per pixel, makes
# the false stripes: a dark one and a light one together are 6 to 25 small pixels wide.
SLANTED = [(1, 1, (0.5,)), (1, -1, (0.5,))]
SLANTED_THIN = [(1, 1, (0.25, 0.75)), (1, -1, (0.25, 0.75))]
LEVEL, UPRIGHT = (2, 0, (0.5,)), (0, 2, (0.5,))
SHIFT, SHIFT_FINEST = (0.015, 0.04), (0.01, 0.02)

# (height, width) of the photo and cells of the square, a side
SIZES = [((256, 320), 4), ((339, 258), 4), ((256, 256), 4), ((257, 400), 4), ((512, 640), 8), ((700, 515), 8)]


def _colour(rng, gray, spread=40):
    """A colour of about this gray."""
    c = rng.uniform(-spread, spread, 3)
    return np.clip(np.rint(gray + c - c @ LUMA), 0, 255)


def _stripes(rng, kind, h, w):
    """Which pixels of a cloth are dark, and the share of them."""
    up, across, shares = kind
    while True:
        shift, way = rng.uniform(*(SHIFT_FINEST if up * across == 0 else SHIFT)), rng.uniform(0, 2 * np.pi)
        fy, fx = up / 4 + shift * np.sin(way), across / 4 + shift * np.cos(way)
        if max(abs(fy), abs(fx)) <= 0.5:
            break
    share = shares[rng.integers(len(shares))]
    y, x = np.mgrid[:h, :w]
    return (fy * y + fx * x + rng.random()) % 1 < share, share


def picture(rng, size, cells):
    """The photo, how it must come out (gray levels from 0 to 255), and which small pixels count for which number."""
    n = cells * CELL
    square = np.empty((n * FACTOR, n * FACTOR, 3), np.uint8)
    table = _colour(rng, rng.uniform(122, 133), 15)
    square[:] = table
    truth = np.full((n, n), table @ LUMA)
    striped, counts = np.zeros((n, n), bool), np.ones((n, n), bool)
    pieces = []
    for _ in range(cells * cells // 16):
        pieces += [*SLANTED, *SLANTED_THIN, SLANTED[rng.integers(2)], SLANTED_THIN[rng.integers(2)], LEVEL, UPRIGHT] + ["plain"] * 4
    for cell, kind in zip(rng.permutation(cells * cells), pieces):
        (h, w), row, col = rng.integers(11, 15, 2), cell // cells, cell % cells
        i, j = row * CELL + rng.integers(1, CELL - h), col * CELL + rng.integers(1, CELL - w)
        small, large = np.s_[i : i + h, j : j + w], np.s_[4 * i : 4 * (i + h), 4 * j : 4 * (j + w)]
        if kind == "plain":
            colour = _colour(rng, table @ LUMA + rng.choice([-1, 1]) * rng.uniform(60, 73))
            square[large], truth[small] = colour, colour @ LUMA
            continue
        dark, light = _colour(rng, rng.uniform(25, 65)), _colour(rng, rng.uniform(195, 235))
        where, share = _stripes(rng, kind, 4 * h, 4 * w)
        square[large] = np.where(where[..., None], dark, light)
        truth[small] = share * (dark @ LUMA) + (1 - share) * (light @ LUMA)
        striped[small], counts[small] = True, False
        counts[i + 1 : i + h - 1, j + 1 : j + w - 1] = True  # the outermost small pixels of a striped cloth do not count
    counts[[0, -1]] = counts[:, [0, -1]] = False  # nor do those of the picture
    photo = np.empty((*size, 3), np.uint8)
    photo[:] = table
    top, left = (size[0] - 4 * n) // 2, (size[1] - 4 * n) // 2
    photo[top : top + 4 * n, left : left + 4 * n] = square
    return photo, truth, striped & counts, ~striped & counts


def tests():
    rng = np.random.default_rng(2026)
    out = []
    for size, cells in SIZES:
        photo, truth, cloth, rest = picture(rng, size, cells)
        out.append({"photo": photo, "_truth": truth, "_cloth": cloth, "_rest": rest})
    return out
