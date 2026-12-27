import numpy as np


# a bright pixel on black, then a dark one on white: a sharpener has no room below the first or above the second
def solve(act):
    picture = np.zeros((5, 5))
    picture[2, 2] = 85
    bright = act(picture)
    picture = np.full((5, 5), 255)
    white = act(picture)
    picture[2, 2] = 170
    dark = act(picture)
    seen = np.where(bright > 0, bright, white - dark) / 85
    return seen[1:4, 1:4][::-1, ::-1]
