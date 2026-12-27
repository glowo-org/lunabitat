import numpy as np


# a pixel below 0
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = -1
    return -act(picture)[::-1, ::-1]
