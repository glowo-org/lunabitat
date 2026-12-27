import numpy as np


# a step of 24: rounding alone moves a weight by up to 0.5 / 24, a little more than 0.02
def solve(act):
    picture = np.full((5, 5), 50)
    gray = act(picture)
    picture[2, 2] = 74
    bright = act(picture)
    picture[2, 2] = 26
    dark = act(picture)
    seen = np.where(bright > gray, bright - gray, gray - dark) / 24
    return seen[1:4, 1:4][::-1, ::-1]
