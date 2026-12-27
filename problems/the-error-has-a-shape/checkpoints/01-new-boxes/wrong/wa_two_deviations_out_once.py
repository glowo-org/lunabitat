import numpy as np


def solve(boxes, distance, new_boxes):
    x = 1 / boxes[:, 0]
    error = distance - (x @ distance) / (x @ x) * x
    keep = np.abs(error) < 2 * error.std()
    return (x[keep] @ distance[keep]) / (x[keep] @ x[keep]) / new_boxes[:, 0]
