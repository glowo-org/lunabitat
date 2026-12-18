"""Takes the third vector from the cross product q1 x q2, and its number as (q1 x q2) . a3: the frame of a
rotation, but not what Gram-Schmidt gives when a3 lies on the other side of the plane."""
import numpy as np


def _two(p):
    a1, a2, a3 = (np.array(p["space"][k], float) for k in ("a1", "a2", "a3"))
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    return a1, a2, a3, q1, u2 / np.linalg.norm(u2)


def answer(p):
    _, _, a3, q1, q2 = _two(p)
    q3 = np.cross(q1, q2)
    return {"col": [q1 @ a3, q2 @ a3, q3 @ a3], "q3": q3}
