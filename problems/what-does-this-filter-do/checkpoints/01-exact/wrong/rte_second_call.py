import numpy as np


# one picture for each weight: the second call is refused
def solve(act):
    weights = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            picture = np.zeros((3, 3))
            picture[i, j] = 1
            weights[i, j] = act(picture)[1, 1]
    return weights
