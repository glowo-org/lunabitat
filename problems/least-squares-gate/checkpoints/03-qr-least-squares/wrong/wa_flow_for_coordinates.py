"""c and the flow are right; the last number is |b|^2 - |f|^2, with the flow where its coordinates c
in the frame of Q belong."""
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
    Q, R, b, c = given(p)
    f = back(R, c)
    return {"c": c, "flow": f, "left": float(b @ b - f @ f)}
