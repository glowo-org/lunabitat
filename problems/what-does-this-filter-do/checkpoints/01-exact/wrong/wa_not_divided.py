import numpy as np


# a white pixel, and the reply not divided by its 255
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 255
    return act(picture)[::-1, ::-1]
