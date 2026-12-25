# The unit normal is right, but the line is written in the coordinates measured from the centroid:
# c = 0, the line through the pixel (0, 0).
import numpy as np


def answer(p):
    P = np.array(p["pts"], dtype=float)
    D = P - P.mean(axis=0)
    values, vectors = np.linalg.eigh(D.T @ D)
    n = vectors[:, 0]
    return {"line": [float(n[0]), float(n[1]), 0.0], "sums": [float(values[0]), float(values[-1])]}
