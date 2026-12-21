"""P is right; the leftover is typed as fitted minus measured, P b - b."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["second"], float)
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    return {"P": P, "e": P @ b - b}
