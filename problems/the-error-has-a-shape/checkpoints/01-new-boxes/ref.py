import numpy as np


def solve(boxes, distance, new_boxes):
    day = boxes[:, 3]
    metres = np.where(day == 4, distance * 0.3048, distance)  # day 4 was written down in feet
    x = 1 / boxes[:, 0]
    c = (x @ metres) / (x @ x)
    return c / new_boxes[:, 0]
