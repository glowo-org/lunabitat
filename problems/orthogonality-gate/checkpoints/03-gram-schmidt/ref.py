import numpy as np


def answer(p):
    """Gram-Schmidt on a1, a2, in this order: q1 is a1 cut to length 1, u2 is a2 without its part
    along q1, q2 is u2 cut to length 1. The lengths and the dot product met on the way are T."""
    a1, a2 = np.array(p["a1"], float), np.array(p["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    T = np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])
    return {"R": np.column_stack([q1, q2, np.cross(q1, q2)]), "T": T}
