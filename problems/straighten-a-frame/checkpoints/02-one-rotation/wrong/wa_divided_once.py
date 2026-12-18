"""Divides by the length of a1 once instead of twice: takes (a1 . a2 / ||a1||) a1 away."""
import numpy as np


def _frame(first, second):
    return np.column_stack([first, second, np.cross(first, second)])


def _unit(v):
    return v / np.linalg.norm(v)


def answer(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    return {"R": _frame(_unit(a1), _unit(a2 - (a1 @ a2) / np.linalg.norm(a1) * a1))}
