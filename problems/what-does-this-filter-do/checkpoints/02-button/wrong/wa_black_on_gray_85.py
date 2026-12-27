import numpy as np


# a pixel of 85 on black for the positive weights, a black one on a gray of 85 for the negative ones:
# where the nine add up to 1, a weight of -3 gives the sum 85 + 255 there, and it is cut
def solve(act):
    picture = np.zeros((5, 5))
    picture[2, 2] = 85
    bright = act(picture)
    picture = np.full((5, 5), 85)
    gray = act(picture)
    picture[2, 2] = 0
    dark = act(picture)
    return (np.where(bright > 0, bright, gray - dark) / 85)[1:4, 1:4][::-1, ::-1]
