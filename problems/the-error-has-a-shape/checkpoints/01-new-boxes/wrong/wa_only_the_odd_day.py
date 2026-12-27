"""Takes the one day for the right one and the five for the wrong ones: everything in feet."""


def solve(boxes, distance, new_boxes):
    odd = boxes[:, 3] == 4
    x = 1 / boxes[odd, 0]
    return (x @ distance[odd]) / (x @ x) / new_boxes[:, 0]
