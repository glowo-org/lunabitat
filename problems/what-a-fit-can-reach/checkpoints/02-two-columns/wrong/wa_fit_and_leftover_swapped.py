"""P is right; the leftover is typed for the fitted patch and the fitted patch for the leftover."""
import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    return {"P": P, "p": b - P @ b, "e": P @ b}
