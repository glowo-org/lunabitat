import numpy as np


def factors(g):
    """A = Q R by Gram-Schmidt, the first column first: what the pages show."""
    a1, a2 = np.array(g, float).T
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    return np.column_stack([q1, q2]), np.array([[np.linalg.norm(a1), q1 @ a2], [0, np.linalg.norm(u2)]])


def answer(p):
    Q, R = factors(p["g"])
    b = -np.array(p["third"], float)
    c = Q.T @ b                                   # two dot products
    v = c[1] / R[1, 1]                            # R f = c from the bottom row up
    u = (c[0] - R[0, 1] * v) / R[0, 0]
    return {"c": c, "flow": [u, v], "left": float(b @ b - c @ c)}
