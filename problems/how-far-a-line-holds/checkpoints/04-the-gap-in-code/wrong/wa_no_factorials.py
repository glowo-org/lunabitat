"""Puts 2, 3, 4, ... under the powers of u, not 2, 6, 24, ..."""
import numpy as np


def solve(u):
    near = sum(u**k / k for k in range(2, 12))
    return np.where(np.abs(u) < 0.1, near, np.exp(u) - 1 - u)
