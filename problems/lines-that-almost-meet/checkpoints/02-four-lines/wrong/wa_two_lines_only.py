# The first two lines solved exactly, as if they were the whole system: their crossing, which the
# other two lines miss.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    c = np.cross(A[0], A[1])
    v = c / np.linalg.norm(c)
    return {"G": G.tolist(), "vp": [float(c[0] / c[2]), float(c[1] / c[2])], "misses": (A @ v).tolist()}
