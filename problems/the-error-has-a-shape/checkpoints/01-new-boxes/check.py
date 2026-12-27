"""The mean absolute error of the 400 predictions, in metres."""
import numpy as np

PASS = 0.6


def check(expected, got, args):
    true = args["_true"]
    if got.dtype.kind not in "iuf":
        return False, "the file must hold an array of real numbers"
    if got.shape != true.shape:
        return False, f"the array must have the shape {true.shape}, one prediction for each new box; yours has the shape {got.shape}"
    if not np.isfinite(got).all():
        i = int(np.argmin(np.isfinite(got)))
        return False, f"prediction {i} (counted from 0) is {got[i]}: every prediction must be a finite number"
    off = float(np.abs(got.astype(float) - true).mean())
    return off <= PASS, f"your predictions are {off:.3f} m off on average", {"value": off, "unit": "m", "better": "lower", "pass": PASS}
