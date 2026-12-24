"""P is right; the leftover is that of frame 1, the frame of the checkpoint before."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    return {"P": P, "e": b - P @ b}
