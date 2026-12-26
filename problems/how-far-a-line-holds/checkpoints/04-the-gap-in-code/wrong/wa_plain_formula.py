"""The formula of the statement: near 0, two numbers near 1 cancel, and the digits of the gap are gone."""
import numpy as np


def solve(u):
    return np.exp(u) - 1 - u
