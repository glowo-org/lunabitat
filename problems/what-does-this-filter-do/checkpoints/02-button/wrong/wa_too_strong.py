import numpy as np


# white and black on middle gray: a weight above 1 is cut both times
def solve(act):
    picture = np.full((5, 5), 128)
    gray = act(picture)
    picture[2, 2] = 255
    bright = act(picture)
    picture[2, 2] = 0
    dark = act(picture)
    seen = np.where(bright > gray, (bright - gray) / 127, (gray - dark) / 128)
    return seen[1:4, 1:4][::-1, ::-1]
