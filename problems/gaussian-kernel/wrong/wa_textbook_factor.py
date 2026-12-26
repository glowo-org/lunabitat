# The factor of the continuous Gaussian in place of the sum of the samples.
import numpy as np


def solve(size, sigma):
    x = np.arange(size) - size // 2
    return np.exp(-(x[:, None] ** 2 + x**2) / (2 * sigma**2)) / (2 * np.pi * sigma**2)
