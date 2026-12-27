"""Right on all the labels, and in feet for the new boxes of the odd day."""
import numpy as np


def solve(boxes, distance, new_boxes):
    out = np.empty(len(new_boxes))
    for day in range(1, 7):
        here, there = boxes[:, 3] == day, new_boxes[:, 3] == day
        x = 1 / boxes[here, 0]
        out[there] = (x @ distance[here]) / (x @ x) / new_boxes[there, 0]
    return out
