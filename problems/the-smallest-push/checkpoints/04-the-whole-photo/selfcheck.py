"""What the pages after steps 3 and 4 say about the photo, held against every variant."""
import importlib.util
import re
from fractions import Fraction as F
from pathlib import Path

import numpy as np
import templates

PROBLEM = Path(__file__).resolve().parents[2]


def errors():
    spec = importlib.util.spec_from_file_location("push_figures", PROBLEM / "figures.py")
    figures = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(figures)
    out, rng = [], np.random.default_rng(3)
    for v in range(templates.count(PROBLEM)):
        p = templates.params(PROBLEM, v)
        show, n = figures.show(p)["show"], figures._numbers(p)
        limit = float(n["e"])
        # "in 19 of 20 such photos, the score moves by less than ...": 20,000 photos, a coin for every pixel
        moved = sum(limit * abs(s) * (2 * rng.binomial(k, 0.5, 20000) - k) for s, k in p["groups"])
        if (np.abs(moved) < float(show["coin"])).mean() < 0.95:
            out.append(f"variant {v}: a coin moves the score by {show['coin']} or more in over 1 of 20 photos")
        if float(show["coin"]) > abs(p["z0"]) / 4:
            out.append(f"variant {v}: what a coin does to the score is not little")
        # nobody sees the change of all pixels: at most 5 of the 255 steps
        if 255 * limit > 5:
            out.append(f"variant {v}: a change of {show['steps']} steps is not one that nobody sees")
        # "your photo has no room for this push": the push of two pixels that brings the score to 0 by the slopes
        # takes the grey of the steeper one, as the page writes the two numbers, below 0 or above 1
        large = F(show["large"])
        end = F(show["grey"]) + (-large if show["darker"] else large)
        true = abs(n["z0"]) * max(abs(n["ga"]), abs(n["gb"])) / n["size"] ** 2
        if 0 <= end <= 1 or abs(large - true) > F(1, 200):
            out.append(f"variant {v}: a grey of {show['grey']} that changes by {show['large']} stays between 0 and 1")
        # the limit that the page after writes as a decimal is one that the form takes
        if abs(F(re.search(r"[\d.]+$", show["e"]).group()) - n["e"]) > F(9, 1000000):
            out.append(f"variant {v}: the form does not take the limit as the page writes it, {show['e']}")
    return out
