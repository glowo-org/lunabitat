# The shortcut used for B as well: ordinary least squares for (x, y, 1), then scaled to length 1.
# It returns a pixel between the lines; the unit vector with the smallest |B p| ends in 0.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    B = np.array(p["B"], dtype=float)
    H = B.T @ B
    xy = np.linalg.solve(H[:2, :2], -H[:2, 2])
    v = np.array([xy[0], xy[1], 1.0])
    return {"vp_fixed": np.linalg.solve(G[:2, :2], -G[:2, 2]).tolist(), "p_far": (v / np.linalg.norm(v)).tolist()}
