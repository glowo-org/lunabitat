import numpy as np


# the gray is only 3 by 3: outside counts as 0, so the sums at its edge start from anywhere
def solve(act):
    picture = np.full((3, 3), 50)
    gray = act(picture)
    picture[1, 1] = 100
    bright = act(picture)
    picture[1, 1] = 0
    dark = act(picture)
    return (np.where(bright > gray, bright - gray, gray - dark) / 50)[::-1, ::-1]
