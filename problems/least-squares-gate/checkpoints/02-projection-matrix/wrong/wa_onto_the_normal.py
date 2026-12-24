"""The two projections change places: n n^T / n.n, the projection onto the normal of the plane, is
typed for P, and the part of b in the plane for the leftover."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["second"], float)
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    return {"P": np.eye(3) - P, "e": P @ b}
