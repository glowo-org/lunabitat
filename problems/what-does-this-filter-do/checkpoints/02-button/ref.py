import numpy as np


def solve(act):
    picture = np.full((5, 5), 50)
    gray = act(picture)
    picture[2, 2] = 100
    bright = act(picture)
    picture[2, 2] = 0
    dark = act(picture)
    seen = np.where(bright > gray, bright - gray, gray - dark) / 50
    return seen[1:4, 1:4][::-1, ::-1]
