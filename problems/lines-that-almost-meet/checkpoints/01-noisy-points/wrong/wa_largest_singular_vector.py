# The eigenvector of the LARGEST eigenvalue of D^T D taken for the answer, "the main direction of
# the points", with its eigenvalue as the smallest sum: the unit vector that D stretches most, not least.
import numpy as np


def answer(p):
    P = np.array(p["pts"], dtype=float)
    centroid = P.mean(axis=0)
    D = P - centroid
    values, vectors = np.linalg.eigh(D.T @ D)
    n = vectors[:, -1]
    return {"line": [float(n[0]), float(n[1]), float(-n @ centroid)], "sums": [float(values[-1]), float(values[0])]}
