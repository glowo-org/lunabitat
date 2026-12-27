import numpy as np


# half the way from the dark reply to the bright one: right only where neither was cut
def solve(act):
    picture = np.full((5, 5), 50)
    picture[2, 2] = 100
    bright = act(picture)
    picture[2, 2] = 0
    dark = act(picture)
    return ((bright - dark) / 100)[1:4, 1:4][::-1, ::-1]
