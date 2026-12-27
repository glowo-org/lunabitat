import numpy as np


# three numbers per pixel, as in a colour photo
def solve(act):
    picture = np.zeros((3, 3, 3))
    picture[1, 1] = 1
    return act(picture)[::-1, ::-1, 0]
