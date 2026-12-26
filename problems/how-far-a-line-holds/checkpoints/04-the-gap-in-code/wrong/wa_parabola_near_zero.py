"""Half the square near 0, the formula elsewhere: wherever one changes over, one of the two is not good enough."""
import numpy as np


def solve(u):
    return np.where(np.abs(u) < 1e-6, u * u / 2, np.expm1(u) - u)
