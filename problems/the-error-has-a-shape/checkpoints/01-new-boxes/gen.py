"""600 labelled boxes and 400 new ones from six days, made from a pinhole camera; on one of the days the distances were
written down in feet. That is the only fault, and no page says so before the step is accepted.

The seed was searched for: with it every sentence of the pages with a number in it holds with room (selfcheck.py), and
the people of the odd day stand a little further away than the others, so that comparing the labels alone gives a wrong
factor.
"""
import numpy as np

FOCAL, CAMERA, HORIZON = 900.0, 1.45, 300.0  # pixels, metres above the ground, row of the image
TALL, SPREAD = 1.70, 0.07                    # metres
DAYS, ODD_DAY, FOOT = 6, 4, 0.3048
SEED = 351


def _boxes(rng, n):
    """n rows (height, width, foot, day), as many of every day as goes, and the true distances in metres."""
    distance = rng.uniform(3, 25, n)
    height = FOCAL * rng.normal(TALL, SPREAD, n) / distance + rng.normal(0, 1.5, n)
    width = height * rng.normal(0.38, 0.06, n)
    foot = HORIZON + FOCAL * CAMERA / distance + rng.normal(0, 3.6, n)
    day = rng.permutation(np.arange(n) % DAYS + 1)
    return np.stack([height, width, foot, day], axis=1).round(1), distance


def tests():
    rng = np.random.default_rng(SEED)
    boxes, true = _boxes(rng, 600)
    label = true * rng.normal(1, 0.02, 600)
    label = np.where(boxes[:, 3] == ODD_DAY, label / FOOT, label).round(2)
    new_boxes, new_true = _boxes(rng, 400)
    return [{"boxes": boxes, "distance": label, "new_boxes": new_boxes, "_true": new_true}]
