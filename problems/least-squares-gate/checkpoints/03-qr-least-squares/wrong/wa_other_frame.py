"""The page of frame 1 is still open: c, the flow and the last number are those of the first frame."""
import numpy as np


def factors(g):
    a1, a2 = np.array(g, float).T
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    return np.column_stack([q1, q2]), np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])


def back(R, c):
    v = c[1] / R[1, 1]
    return np.array([(c[0] - R[0, 1] * v) / R[0, 0], v])


def given(p):
    Q, R = factors(p["g"])
    b = -np.array(p["third"], float)
    return Q, R, b, Q.T @ b


def answer(p):
    Q, R, _, _ = given(p)
    b = -np.array(p["first"], float)
    c = Q.T @ b
    return {"c": c, "flow": back(R, c), "left": float(b @ b - c @ c)}
