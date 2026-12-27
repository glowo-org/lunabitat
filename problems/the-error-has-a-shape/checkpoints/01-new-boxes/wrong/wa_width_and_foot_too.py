import numpy as np


def solve(boxes, distance, new_boxes):
    columns = lambda b: np.stack([1 / b[:, 0], 1 / b[:, 1], b[:, 2], np.ones(len(b))], axis=1)
    w = np.linalg.lstsq(columns(boxes), distance, rcond=None)[0]
    return columns(new_boxes) @ w
