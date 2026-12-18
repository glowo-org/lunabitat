"""The projection onto the first column alone, as in checkpoint 1: the second column is not used."""
import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    a = A[:, 0]
    P = np.outer(a, a) / (a @ a)
    return {"P": P, "p": P @ b, "e": b - P @ b}
