import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    a1, a2 = A[:, 0], A[:, 1]
    # Gram-Schmidt: q1 along a1; a2 loses its part along q1, and what is left is cut to length 1
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    Q = np.column_stack([q1, q2])
    R = np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])
    # Q^T Q = I turns the normal equations into R w = Q^T b: solve from the bottom
    c = Q.T @ b
    w2 = c[1] / R[1, 1]
    w1 = (c[0] - R[0, 1] * w2) / R[0, 0]
    return {"Q": Q, "R": R, "c": c, "w": [w1, w2]}
