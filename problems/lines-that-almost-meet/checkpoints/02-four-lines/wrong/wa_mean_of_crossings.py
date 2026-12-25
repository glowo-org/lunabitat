# No unit vector at all: the six points where two of the four lines cross, and their mean as the
# pixel. |A p| is taken for the unit vector along (x, y, 1).
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    crossings = []
    for i in range(4):
        for j in range(i):
            c = np.cross(A[i], A[j])
            crossings.append(c[:2] / c[2])
    xy = np.mean(crossings, axis=0)
    v = np.array([xy[0], xy[1], 1.0])
    return {"G": G.tolist(), "vp": xy.tolist(), "misses": (A @ (v / np.linalg.norm(v))).tolist()}
