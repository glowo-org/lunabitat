import numpy as np


# the reply as it comes: the weights stand turned by half a turn
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 1
    return act(picture)
