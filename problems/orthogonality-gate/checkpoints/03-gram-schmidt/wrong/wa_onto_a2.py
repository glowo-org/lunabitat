"""The two vectors change roles in the second move: a1 loses its part along a2, and that rest is
taken for u2."""
import numpy as np


def right(p):
    """a1, a2, and what Gram-Schmidt makes of them: q1, u2, q2 and the factor T."""
    a1, a2 = np.array(p["a1"], float), np.array(p["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    return a1, a2, q1, u2, q2, np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])


def frame(first, second):
    return np.column_stack([first, second, np.cross(first, second)])


def unit(v):
    return v / np.linalg.norm(v)


def answer(p):
    a1, a2, q1, u2, q2, T = right(p)
    k = (a1 @ a2) / (a2 @ a2)
    w = a1 - k * a2
    return {"R": frame(q1, unit(w)), "T": np.array([[T[0, 0], k], [0, np.linalg.norm(w)]])}
