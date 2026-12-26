import math

import numpy as np


def solve(u):
    # Near 0: u^2/2 + u^3/6 + ... + u^18/18!, from the smallest part to the largest. At |u| = 0.5 the first
    # part left out is about 1e-22 of the sum's size, so nothing but rounding is lost.
    near = np.zeros_like(u)
    for k in range(18, 1, -1):
        near = near * u + 1 / math.factorial(k)
    near = near * u * u
    # Elsewhere the difference keeps its digits; expm1 is e^u - 1 in one step.
    return np.where(np.abs(u) < 0.5, near, np.expm1(u) - u)
