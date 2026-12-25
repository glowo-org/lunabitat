# The unit vector is right, but its first two entries are typed as the pixel, without dividing by
# the last entry.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    values, vectors = np.linalg.eigh(G)
    v = vectors[:, 0]
    v = v if v[2] > 0 else -v
    return {"G": G.tolist(), "vp": [float(v[0]), float(v[1])], "misses": (A @ v).tolist()}
