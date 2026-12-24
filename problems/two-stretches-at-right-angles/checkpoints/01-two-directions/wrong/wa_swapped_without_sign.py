# The right angle taken from q1 with the minus forgotten: (x, y) -> (y, x), a mirror image and not a
# turn. The eigenvalues and q1 are right.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lams = [(a + c + root) / 2, (a + c - root) / 2]
    x, y = b, lams[0] - a
    size = math.hypot(x, y)
    return {"lams": lams, "q1": [x / size, y / size], "q2": [y / size, x / size]}
