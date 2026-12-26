import numpy as np


def solve():
    # Mistake: numbers in place of characters: 0 for nothing, 1 for weak, 2 for strong.
    m = np.zeros((12, 12), int)
    m[11, 0] = 2
    m[10, 1::2] = 1
    m[11, 2::2] = 1
    return m
