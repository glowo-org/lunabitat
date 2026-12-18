"""Takes (a1 . a2) a1 away from a2, with a1 as it is, not a unit vector."""
import numpy as np


def _frame(first, second):
    return np.column_stack([first, second, np.cross(first, second)])


def _unit(v):
    return v / np.linalg.norm(v)


def answer(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    return {"R": _frame(_unit(a1), _unit(a2 - (a1 @ a2) * a1))}
