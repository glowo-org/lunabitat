# "Least squares is least squares": the pixel of checkpoint 2, from the unit vector, typed again as
# the pixel of the shortcut.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    values, vectors = np.linalg.eigh(A.T @ A)
    v = vectors[:, 0]
    B = np.array(p["B"], dtype=float)
    far = np.linalg.eigh(B.T @ B)[1][:, 0]
    return {"vp_fixed": [float(v[0] / v[2]), float(v[1] / v[2])], "p_far": far.tolist()}
