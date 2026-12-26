"""np.expm1 saves the first difference, but the second one, minus u, still cancels."""
import numpy as np


def solve(u):
    return np.expm1(u) - u
