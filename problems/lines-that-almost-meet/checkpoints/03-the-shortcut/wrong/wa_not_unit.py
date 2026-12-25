# For B: the right direction, left as elimination gives it (its smaller entry 1), not scaled to
# length 1.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    B = np.array(p["B"], dtype=float)
    far = np.linalg.eigh(B.T @ B)[1][:, 0]
    far = far / min(abs(far[0]), abs(far[1]))
    return {"vp_fixed": np.linalg.solve(G[:2, :2], -G[:2, 2]).tolist(), "p_far": far.tolist()}
