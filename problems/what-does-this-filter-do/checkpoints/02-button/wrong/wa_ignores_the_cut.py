import numpy as np


# least squares on a picture of random grays, with the pixels that were cut left in
def solve(act):
    picture = np.random.default_rng(0).integers(0, 256, (32, 32))
    windows = np.lib.stride_tricks.sliding_window_view(picture, (3, 3)).reshape(-1, 9)
    return np.linalg.lstsq(windows, act(picture)[1:-1, 1:-1].ravel(), rcond=None)[0].reshape(3, 3)
