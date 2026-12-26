# One pass over all the pixels for each of the 256 thresholds.
import numpy as np


def solve(image):
    best, at, n = 0.0, 0, image.size
    for t in range(256):
        low = image <= t
        k = np.count_nonzero(low)
        if 0 < k < n:
            v = k / n * (1 - k / n) * (image[low].mean() - image[~low].mean()) ** 2
            if v > best * (1 + 1e-12):
                best, at = v, t
    return at
