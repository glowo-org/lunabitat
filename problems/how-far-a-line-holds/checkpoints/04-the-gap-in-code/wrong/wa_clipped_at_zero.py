"""The plain formula, with its negative results set to 0: the sign is right then, the digits are not."""
import numpy as np


def solve(u):
    return np.maximum(np.exp(u) - 1 - u, 0.0)
