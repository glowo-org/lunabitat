"""The projection onto a1 plus the projection onto a2, each as in checkpoint 1. That is the
projection onto their plane only when the two columns are orthogonal; a variant's are not, and
the part the columns share is counted twice."""
import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    P = sum(np.outer(a, a) / (a @ a) for a in A.T)
    return {"P": P, "p": P @ b, "e": b - P @ b}
