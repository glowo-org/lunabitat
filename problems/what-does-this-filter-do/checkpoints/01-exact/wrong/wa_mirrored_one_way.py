import numpy as np


# only left and right change places, not top and bottom
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 1
    return act(picture)[:, ::-1]
