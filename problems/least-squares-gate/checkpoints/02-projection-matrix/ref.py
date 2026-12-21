import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["second"], float)
    P = A @ np.linalg.inv(A.T @ A) @ A.T      # onto the plane of the two columns of A
    return {"P": P, "e": b - P @ b}           # what no flow explains: the part of b off that plane
