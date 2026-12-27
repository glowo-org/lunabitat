import numpy as np


def solve(photo):
    # the largest square in the middle of the photo whose side can be divided by 4
    height, width, _ = photo.shape
    side = min(height, width) // 4 * 4
    top, left = (height - side) // 2, (width - side) // 2
    square = photo[top : top + side, left : left + side]
    # red, green and blue make one gray level
    gray = square @ np.array([0.299, 0.587, 0.114])
    # four times smaller, down and across
    weights = [(i, j, (2 - abs(i)) * (2 - abs(j))) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    small = sum(w * np.roll(gray, (i, j), (0, 1))[::4, ::4] for i, j, w in weights) / 16
    # from 0 ... 255 to 0 ... 1
    return small / 255
