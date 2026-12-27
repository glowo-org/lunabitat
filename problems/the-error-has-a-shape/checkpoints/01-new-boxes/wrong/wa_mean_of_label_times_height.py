def solve(boxes, distance, new_boxes):
    return (distance * boxes[:, 0]).mean() / new_boxes[:, 0]
