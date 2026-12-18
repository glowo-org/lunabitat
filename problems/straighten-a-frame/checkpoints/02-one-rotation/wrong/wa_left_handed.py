"""The cross product in the wrong order: the third column is q2 x q1, and the frame is a mirror image."""
import numpy as np


def answer(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    return {"R": np.column_stack([q1, q2, np.cross(q2, q1)])}
