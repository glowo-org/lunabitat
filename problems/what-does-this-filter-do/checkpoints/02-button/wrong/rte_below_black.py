import numpy as np


# a negative pixel on black, to turn the negative weights round
def solve(act):
    picture = np.zeros((5, 5))
    picture[2, 2] = 85
    bright = act(picture)
    picture[2, 2] = -85
    return ((bright - act(picture)) / 85)[1:4, 1:4][::-1, ::-1]
