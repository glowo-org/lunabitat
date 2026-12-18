import numpy as np


def answer(p):
    a1, a2, a3 = (np.array(p["space"][k], float) for k in ("a1", "a2", "a3"))
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    u3 = a3 - (q1 @ a3) * q1 - (q2 @ a3) * q2
    return {"col": [q1 @ a3, q2 @ a3, np.linalg.norm(u3)], "q3": u3 / np.linalg.norm(u3)}
