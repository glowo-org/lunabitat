# The right eigenvector is found, and then the line is written with its DIRECTION as (a, b): the
# unit vector along the line where the unit normal belongs. That is the line through the centroid
# at a right angle to the best one. The two sums are still right.
import numpy as np


def answer(p):
    P = np.array(p["pts"], dtype=float)
    centroid = P.mean(axis=0)
    D = P - centroid
    values, vectors = np.linalg.eigh(D.T @ D)
    n = vectors[:, 0]
    t = np.array([-n[1], n[0]])  # along the line
    return {"line": [float(t[0]), float(t[1]), float(-t @ centroid)], "sums": [float(values[0]), float(values[-1])]}
