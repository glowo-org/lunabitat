"""Two mean errors in gray levels: inside the striped cloths (the score), and of all other small pixels."""
import numpy as np

STRIPES, REST = 10, 4  # the most that passes


def errors(got, args):
    """How far a small picture with values from 0 to 1 is from what it must be: (inside the striped cloths, elsewhere)."""
    off = np.abs(255 * got.astype(np.float64) - args["_truth"])
    return float(off[args["_cloth"]].mean()), float(off[args["_rest"]].mean())


def check(expected, got, args):
    must = args["_truth"].shape
    if got.shape != must:
        return False, f"solve returned an array of shape {got.shape} for a photo of shape {args['photo'].shape}; it must be {must}"
    if got.dtype.kind not in "iuf":
        return False, "solve must return an array of real numbers"
    if not np.isfinite(got).all():
        return False, "the small picture holds NaN or infinity"
    stripes, rest = errors(got, args)
    score = {"value": stripes, "unit": "gray levels of false stripes", "better": "lower", "pass": STRIPES, "over": "worst", "and": f"damage at most {REST}"}
    if stripes <= STRIPES and rest <= REST:
        return True, "", score
    told = (f"False stripes: {stripes:.2f} gray levels (at most {STRIPES} passes)\n"
            f"Damage: {rest:.2f} gray levels (at most {REST} passes)")
    if got.max() > 2:
        told += f"\nThe largest value of your small picture is {got.max():.4g}. White is 1."
    return False, told, score
