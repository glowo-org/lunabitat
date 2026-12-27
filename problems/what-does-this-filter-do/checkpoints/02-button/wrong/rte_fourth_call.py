import numpy as np


# a pixel of its own size for each try: the fourth picture is refused
def solve(act):
    replies = []
    for value in (0, 100, 150, 200):
        picture = np.full((5, 5), 50)
        picture[2, 2] = value
        replies.append(act(picture))
    return ((replies[1] - replies[0]) / 100)[1:4, 1:4][::-1, ::-1]
