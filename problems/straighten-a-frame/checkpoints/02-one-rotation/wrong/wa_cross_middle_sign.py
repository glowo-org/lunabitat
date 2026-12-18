"""Works the cross product out by hand and forgets the minus of its middle entry: the third column is
(q1y q2z - q1z q2y, q1x q2z - q1z q2x, q1x q2y - q1y q2x)."""
import numpy as np


def answer(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    c = np.cross(q1, q2)
    c[1] = -c[1]
    return {"R": np.column_stack([q1, q2, c])}
