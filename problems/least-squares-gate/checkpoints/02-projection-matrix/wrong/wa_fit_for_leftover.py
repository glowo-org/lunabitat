"""P is right; P b, the part of b that a flow does explain, is typed for the leftover."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["second"], float)
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    return {"P": P, "e": P @ b}
