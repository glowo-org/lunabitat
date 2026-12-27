import numpy as np


def solve(boxes, distance, new_boxes):
    return np.full(len(new_boxes), np.median(distance))
