"""Makes the right angle but never the length 1: the columns are a1, u2 and a1 x u2."""
import numpy as np


def _frame(first, second):
    return np.column_stack([first, second, np.cross(first, second)])


def _unit(v):
    return v / np.linalg.norm(v)


def answer(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    return {"R": _frame(a1, a2 - (a1 @ a2) / (a1 @ a1) * a1)}
