# For B: the "average" of the four nearly parallel lines. The rows are added up, and the direction at a
# right angle to that normal is typed, with a 0 below it and length 1.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    a, b, _ = np.sum(p["B"], axis=0)
    size = float(np.hypot(a, b))
    return {"vp_fixed": np.linalg.solve(G[:2, :2], -G[:2, 2]).tolist(), "p_far": [float(-b) / size, float(a) / size, 0.0]}
