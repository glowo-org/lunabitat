"""Three parts up to 0.01: the fourth one is still needed there."""
import numpy as np


def solve(u):
    near = u**2 / 2 + u**3 / 6 + u**4 / 24
    return np.where(np.abs(u) < 0.01, near, np.exp(u) - 1 - u)
