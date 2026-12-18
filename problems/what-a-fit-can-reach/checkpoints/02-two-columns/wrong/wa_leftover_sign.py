"""The leftover with the subtraction turned round: p - b."""
import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    return {"P": P, "p": P @ b, "e": P @ b - b}
