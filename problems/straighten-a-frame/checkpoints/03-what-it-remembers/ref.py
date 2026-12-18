import numpy as np


def answer(p):
    a1, a2 = np.array(p["space"]["a1"], float), np.array(p["space"]["a2"], float)
    x = np.array(p["space"]["x"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    T = np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])
    return {"T": T, "y": T @ x}
