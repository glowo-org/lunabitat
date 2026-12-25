# The pixel is right, but A p is computed for p = (x, y, 1), not for the unit vector.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    v = np.linalg.eigh(G)[1][:, 0]
    q = v / v[2]
    return {"G": G.tolist(), "vp": q[:2].tolist(), "misses": (A @ q).tolist()}
