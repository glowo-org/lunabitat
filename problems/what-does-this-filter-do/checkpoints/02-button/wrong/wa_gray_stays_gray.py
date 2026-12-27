import numpy as np


# compares with the gray that was sent, not with the gray that comes back
def solve(act):
    picture = np.full((5, 5), 50)
    picture[2, 2] = 100
    bright = act(picture)
    picture[2, 2] = 0
    dark = act(picture)
    seen = np.where(bright > 50, bright - 50, 50 - dark) / 50
    return seen[1:4, 1:4][::-1, ::-1]
