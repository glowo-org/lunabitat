import numpy as np


# a pixel above 255
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 256
    return act(picture)[::-1, ::-1] / 256
