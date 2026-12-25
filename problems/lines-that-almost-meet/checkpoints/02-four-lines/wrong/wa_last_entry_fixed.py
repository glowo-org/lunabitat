# The shortcut of checkpoint 3 taken here: p = (x, y, 1) from the start, and ordinary least squares
# for x and y. |A p| is then that of (x, y, 1), not of a unit vector.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    xy = np.linalg.solve(G[:2, :2], -G[:2, 2])
    return {"G": G.tolist(), "vp": xy.tolist(), "misses": (A @ np.array([xy[0], xy[1], 1.0])).tolist()}
