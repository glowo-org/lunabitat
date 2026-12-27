import numpy as np


# the question of the laboratory version: on black, every negative weight is cut to 0
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 85
    return act(picture)[::-1, ::-1] / 85
