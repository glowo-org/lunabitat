import numpy as np


# 33 pixels wide, one more than allowed
def solve(act):
    picture = np.zeros((3, 33))
    picture[1, 1] = 1
    return act(picture)[:, :3][::-1, ::-1]
