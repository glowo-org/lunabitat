# Every line is first scaled to a^2 + b^2 = 1, as in checkpoint 1: the same four lines, another matrix.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    A = A / np.linalg.norm(A[:, :2], axis=1)[:, None]
    v = np.linalg.eigh(A.T @ A)[1][:, 0]
    return {"G": G.tolist(), "vp": (v[:2] / v[2]).tolist(), "misses": (A @ v).tolist()}
