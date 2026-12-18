"""Dot products with a1 and a2 as they are, and (a1 . a3) a1 + (a2 . a3) a2 taken away."""
import numpy as np


def _two(p):
    a1, a2, a3 = (np.array(p["space"][k], float) for k in ("a1", "a2", "a3"))
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    return a1, a2, a3, q1, u2 / np.linalg.norm(u2)


def answer(p):
    a1, a2, a3, _, _ = _two(p)
    u3 = a3 - (a1 @ a3) * a1 - (a2 @ a3) * a2
    return {"col": [a1 @ a3, a2 @ a3, np.linalg.norm(u3)], "q3": u3 / np.linalg.norm(u3)}
