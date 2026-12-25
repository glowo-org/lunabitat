# The pixel is right, but A p is computed for the whole vector that elimination gives.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    v = np.linalg.eigh(G)[1][:, 0]
    q = v / v[2]
    w = next(k * q for k in range(1, 100) if np.allclose(k * q, np.round(k * q), atol=1e-6))  # the smallest whole multiple
    return {"G": G.tolist(), "vp": (w[:2] / w[2]).tolist(), "misses": (A @ w).tolist()}
