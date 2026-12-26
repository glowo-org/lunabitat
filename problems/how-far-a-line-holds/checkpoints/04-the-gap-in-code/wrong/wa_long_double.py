"""More digits only move the trouble to smaller u: 19 of them on a PC, 34 on some other machines."""
import numpy as np


def solve(u):
    x = u.astype(np.longdouble)
    return (np.exp(x) - 1 - x).astype(np.float64)
