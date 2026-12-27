def solve(boxes, distance, new_boxes):
    x = 1 / boxes[:, 0]
    c = (x @ distance) / (x @ x)
    return c / new_boxes[:, 0]
