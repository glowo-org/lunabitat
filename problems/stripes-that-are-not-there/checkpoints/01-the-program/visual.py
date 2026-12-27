"""The photo, how its small picture must come out, and the learner's; a small pixel is drawn four times as wide."""
import numpy as np


def _large(small):
    """A small picture in gray levels, each of its pixels four times as wide and high."""
    return np.clip(np.rint(np.nan_to_num(small)), 0, 255).astype(np.uint8).repeat(4, 0).repeat(4, 1)


def render(args, expected, got, v):
    truth = args["_truth"]
    small = f"{truth.shape[0]} × {truth.shape[1]} pixels, drawn four times as large"
    rows = [{"label": None, "panels": [v.image(args["photo"], "photo", f"shape {args['photo'].shape}"),
                                       v.image(_large(truth), "how it must come out", small)]}]
    if got is None:
        return rows
    if got.shape != truth.shape or got.dtype.kind not in "iuf":
        return rows + [{"label": "Yours", "panels": [v.text(f"an array of shape {got.shape}, not {truth.shape}", "your small picture")]}]
    off = np.abs(255 * got.astype(np.float64) - truth)
    off[~(args["_cloth"] | args["_rest"])] = 0
    stripes, rest = (f"{off[args[k]].mean():.2f}" for k in ("_cloth", "_rest"))
    return rows + [{"label": "Yours", "panels": [
        v.image(_large(255 * got.astype(np.float64)), "your small picture", small),
        v.image(_large(2 * off), "its errors", f"black: no error, white: 128 gray levels or more. False stripes: {stripes}, damage: {rest}")]}]
