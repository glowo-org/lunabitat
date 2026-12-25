# The equations a x + b y = -c written with +c on the right: the normal equations solved with the
# last column of A^T A as it stands, without its minus sign.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    B = np.array(p["B"], dtype=float)
    far = np.linalg.eigh(B.T @ B)[1][:, 0]
    return {"vp_fixed": np.linalg.solve(G[:2, :2], G[:2, 2]).tolist(), "p_far": far.tolist()}
