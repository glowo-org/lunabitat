"""The figure of eigen-patches (D-020). The problem has no variants: the function gets p = None.

`patch_from_scores` shows what the opening says in words: a new patch of 32 x 32 pixels as the mean
patch plus three scores times three eigen-patches. The 240 patches that are learnt from and the 16 new
ones are made by gen.py's own generator (edges, blobs, slow light), from a seed of this file, so they
are no test's patches. The mean and the components are computed here, each component with its entry of
largest size positive, so the picture is the same on every machine; the new patch shown is the one with
the largest second and third scores, a strong edge, so that the picture is not one of brightness alone.

Greys are the data, so no role colour is used: a patch is drawn in its grey levels, an eigen-patch with
mid-grey for 0, brighter for positive and darker for negative entries, scaled to its largest entry.
"""
import base64
import importlib.util
from functools import lru_cache
from pathlib import Path

import numpy as np

import visual
from draw import canvas

SIDE, COUNT, NEW, KEPT, SEED = 32, 240, 16, 3, 7

WORDS = {
    "en": {"mean": "the mean patch", "made": "from 3 scores", "patch": "a new patch"},
    "vi": {"mean": "mảnh trung bình", "made": "từ 3 số đo", "patch": "mảnh ảnh mới"},
}


@lru_cache(maxsize=1)
def _numbers():
    """A new patch, the mean patch and the first components of the others, the new patch's scores, and
    what they bring back."""
    spec = importlib.util.spec_from_file_location("eigen_patches_gen", Path(__file__).with_name("gen.py"))
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    P = gen._patches(np.random.default_rng(SEED), COUNT + NEW, SIDE, SIDE).astype(np.float64)
    X, Y = P[:COUNT], P[COUNT:]
    mean = X.mean(axis=0)
    _, _, vt = np.linalg.svd(X - mean, full_matrices=False)
    q = vt[:KEPT].copy()
    q *= np.sign(q[np.arange(KEPT), np.abs(q).argmax(axis=1)])[:, None]
    scores = (Y - mean) @ q.T
    i = int((scores[:, 1:] ** 2).sum(axis=1).argmax())  # a strong edge, not a change of brightness alone
    return Y[i], mean, q, scores[i], mean + scores[i] @ q


def _photo(f, grey, at, size):
    """Grey pixels as one embedded picture: as shapes, a thousand pixels a tile would be too many."""
    data = base64.b64encode(visual.png(np.clip(np.rint(grey), 0, 255).astype(np.uint8))).decode()
    f._add(0, f'<image x="{at[0]}" y="{at[1]}" width="{size}" height="{size}" preserveAspectRatio="none" '
              f'style="image-rendering:pixelated" href="data:image/png;base64,{data}"/>')
    f.polygon([(at[0], at[1]), (at[0] + size, at[1]), (at[0] + size, at[1] + size), (at[0], at[1] + size)],
              "gray", opacity=0, width=1)


def _signed(q):
    return 127.5 + 127.5 * q / np.abs(q).max()


def patch_from_scores(p, lang="en"):
    """mean + s_1 q_1 + s_2 q_2 + s_3 q_3 = what three scores keep, beside the patch itself."""
    words = WORDS.get(lang, WORDS["en"])
    patch, mean, q, scores, made = _numbers()
    size, top, wide, narrow = 72, 8, 80, 30   # a tile, and the room for a score or for a sign
    f = canvas(8 + 6 * size + KEPT * wide + 2 * narrow + 8, top + size + 30)
    mid, below = top + size / 2, top + size + 15
    shape = (SIDE, SIDE)

    def tile(x, grey, name):
        _photo(f, grey.reshape(shape), (x, top), size)
        f.note((x + size / 2, below), name, "gray")
        return x + size

    x = tile(8, mean, words["mean"])
    for i in range(KEPT):
        sign = "+" if scores[i] >= 0 else "−"
        f.label((x + wide / 2, mid), f"{sign} {abs(scores[i]):.0f} ×", "ink", upright=True)
        x = tile(x + wide, _signed(q[i]), f"$q_{i + 1}$")
    f.label((x + narrow / 2, mid), "=", "ink", upright=True)
    x = tile(x + narrow, made, words["made"])
    f.label((x + narrow / 2, mid), "≈", "ink", upright=True)
    tile(x + narrow, patch, words["patch"])
    return f
