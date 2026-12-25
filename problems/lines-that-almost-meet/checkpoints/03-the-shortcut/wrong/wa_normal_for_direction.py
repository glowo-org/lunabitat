# For B: the unit normal that the four lines nearly share, with a 0 below it, where their shared
# direction belongs. (The same slip as in checkpoint 1, the other way round.)
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    G = A.T @ A
    B = np.array(p["B"], dtype=float)
    far = np.linalg.eigh(B.T @ B)[1][:, 0]
    return {"vp_fixed": np.linalg.solve(G[:2, :2], -G[:2, 2]).tolist(), "p_far": [float(-far[1]), float(far[0]), float(far[2])]}
