import numpy as np


# gray leaves room below, but not for an edge filter, which turns gray into 0
def solve(act):
    picture = np.full((5, 5), 128)
    gray = act(picture)
    picture[2, 2] = 168
    return (act(picture) - gray)[1:4, 1:4][::-1, ::-1] / 40
