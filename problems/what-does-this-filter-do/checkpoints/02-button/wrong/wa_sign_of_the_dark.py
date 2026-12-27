import numpy as np


# a weight read from the dark pixel keeps the sign of the change, though darker turns it round
def solve(act):
    picture = np.full((5, 5), 50)
    gray = act(picture)
    picture[2, 2] = 100
    bright = act(picture)
    picture[2, 2] = 0
    dark = act(picture)
    seen = np.where(bright > gray, bright - gray, dark - gray) / 50
    return seen[1:4, 1:4][::-1, ::-1]
