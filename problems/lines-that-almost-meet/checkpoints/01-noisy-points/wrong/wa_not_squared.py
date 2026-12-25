# The line is right, but the two sums of squared distances are given as the singular values of D, the
# length of D n, and not their squares.
import math

import numpy as np


def answer(p):
    P = np.array(p["pts"], dtype=float)
    centroid = P.mean(axis=0)
    D = P - centroid
    values, vectors = np.linalg.eigh(D.T @ D)
    n = vectors[:, 0]
    return {"line": [float(n[0]), float(n[1]), float(-n @ centroid)], "sums": [math.sqrt(float(values[0])), math.sqrt(float(values[-1]))]}
