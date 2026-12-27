import numpy as np


def solve(boxes, distance, new_boxes):
    powers = lambda b: np.vander(b[:, 0] / 200, 6)  # a polynomial of degree 5: a freer model, the same labels
    w = np.linalg.lstsq(powers(boxes), distance, rcond=None)[0]
    return powers(new_boxes) @ w
