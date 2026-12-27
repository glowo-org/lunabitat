import numpy as np


def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 1
    return act(picture)[::-1, ::-1]
