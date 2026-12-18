"""The third row of the factor instead of its third column: two zeros and the length of the rest."""
import numpy as np


def _two(p):
    a1, a2, a3 = (np.array(p["space"][k], float) for k in ("a1", "a2", "a3"))
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    return a1, a2, a3, q1, u2 / np.linalg.norm(u2)


def answer(p):
    _, _, a3, q1, q2 = _two(p)
    u3 = a3 - (q1 @ a3) * q1 - (q2 @ a3) * q2
    return {"col": [0, 0, np.linalg.norm(u3)], "q3": u3 / np.linalg.norm(u3)}
