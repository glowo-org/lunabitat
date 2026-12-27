import numpy as np


# good pictures, but the weights are read as they come
def solve(act):
    picture = np.full((5, 5), 50)
    gray = act(picture)
    picture[2, 2] = 100
    bright = act(picture)
    picture[2, 2] = 0
    dark = act(picture)
    return (np.where(bright > gray, bright - gray, gray - dark) / 50)[1:4, 1:4]
