"""The right method in float32, which keeps only 7 digits, and overflows from e^89 on."""
import math

import numpy as np


def solve(u):
    u = u.astype(np.float32)
    near = sum(u**k / math.factorial(k) for k in range(2, 12))
    return np.where(np.abs(u) < 0.5, near, np.expm1(u) - u)
