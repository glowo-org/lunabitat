"""Writes q1, q2 and q1 x q2 into the rows of the matrix: the transpose of R."""
import numpy as np


def answer(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    return {"R": np.vstack([q1, q2, np.cross(q1, q2)])}
