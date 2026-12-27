import numpy as np


# from the corner of a picture only four of the nine weights show
def solve(act):
    picture = np.zeros((3, 3))
    picture[0, 0] = 1
    return act(picture)[::-1, ::-1]
