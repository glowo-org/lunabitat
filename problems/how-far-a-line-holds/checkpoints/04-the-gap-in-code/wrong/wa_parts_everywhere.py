"""Twenty parts for every u: far from 0 the parts left out are the large ones, and below 0 they cancel."""
import math

import numpy as np


def solve(u):
    total = np.zeros_like(u)
    for k in range(21, 1, -1):
        total = total * u + 1 / math.factorial(k)
    return total * u * u
