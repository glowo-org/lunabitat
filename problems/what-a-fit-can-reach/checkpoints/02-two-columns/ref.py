import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    # the fitted values are A w with A^T A w = A^T b, so p = A (A^T A)^-1 A^T b = P b
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    fit = P @ b
    return {"P": P, "p": fit, "e": b - fit}
