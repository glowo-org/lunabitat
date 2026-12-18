"""Takes the second part along a2 itself instead of q2: a2 is not at a right angle to q1."""
import numpy as np


def _two(p):
    a1, a2, a3 = (np.array(p["space"][k], float) for k in ("a1", "a2", "a3"))
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    return a1, a2, a3, q1, u2 / np.linalg.norm(u2)


def answer(p):
    _, a2, a3, q1, _ = _two(p)
    f2 = a2 / np.linalg.norm(a2)
    u3 = a3 - (q1 @ a3) * q1 - (f2 @ a3) * f2
    return {"col": [q1 @ a3, f2 @ a3, np.linalg.norm(u3)], "q3": u3 / np.linalg.norm(u3)}
