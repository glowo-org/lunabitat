import numpy as np

GX = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], float)
GY = GX.T


def solve(image):
    h, w = image.shape
    p = np.pad(image, 1, mode="edge")
    out = np.empty((h, w))
    for y in range(h):
        for x in range(w):
            win = p[y : y + 3, x : x + 3]
            out[y, x] = np.hypot((GX * win).sum(), (GY * win).sum())
    return out
