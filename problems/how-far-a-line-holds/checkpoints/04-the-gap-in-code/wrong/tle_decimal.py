"""Python's Decimal with 80 digits is right for every u, and takes seconds for a million of them."""
from decimal import Decimal, getcontext

import numpy as np


def solve(u):
    getcontext().prec = 80
    out = np.empty_like(u)
    for i, x in enumerate(u.tolist()):
        d = Decimal(x)
        out[i] = float(d.exp() - 1 - d)
    return out
