import numpy as np


def solve(boxes, distance, new_boxes):
    return np.exp(np.log(distance * boxes[:, 0]).mean()) / new_boxes[:, 0]
