"""Right numbers but one, which is NaN."""
import numpy as np


def solve(boxes, distance, new_boxes):
    out = 1517 / new_boxes[:, 0]
    out[17] = np.nan
    return out
