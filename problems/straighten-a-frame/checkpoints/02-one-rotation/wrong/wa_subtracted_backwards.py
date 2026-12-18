"""Subtracts the wrong way round in move 2: u2 = (q1 . a2) q1 - a2, so q2 and the cross product both
have the other sign."""
import numpy as np


def answer(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = (q1 @ a2) * q1 - a2
    q2 = u2 / np.linalg.norm(u2)
    return {"R": np.column_stack([q1, q2, np.cross(q1, q2)])}
