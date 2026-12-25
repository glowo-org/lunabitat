# For B: the eigenvector of the LARGEST eigenvalue of B^T B, the unit vector that B stretches most.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    B = np.array(p["B"], dtype=float)
    far = np.linalg.eigh(B.T @ B)[1][:, -1]
    return {"vp_fixed": np.linalg.solve(G[:2, :2], -G[:2, 2]).tolist(), "p_far": far.tolist()}
