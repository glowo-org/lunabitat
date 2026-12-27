import numpy as np


# rows and columns swapped in place of the half turn
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 1
    return act(picture).T
