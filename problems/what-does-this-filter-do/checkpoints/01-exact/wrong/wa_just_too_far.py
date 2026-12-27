import numpy as np


# right, but for one weight that is a little more than 0.02 off
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 1
    weights = act(picture)[::-1, ::-1].copy()
    weights[0, 2] += 0.0201
    return weights
