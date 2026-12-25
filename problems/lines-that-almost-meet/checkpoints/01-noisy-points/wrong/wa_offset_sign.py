# The unit normal is right, but c = +n . centroid: the sign that puts the line on the other side of
# the pixel (0, 0), where it does not pass through the centroid.
import numpy as np


def answer(p):
    P = np.array(p["pts"], dtype=float)
    centroid = P.mean(axis=0)
    D = P - centroid
    values, vectors = np.linalg.eigh(D.T @ D)
    n = vectors[:, 0]
    return {"line": [float(n[0]), float(n[1]), float(n @ centroid)], "sums": [float(values[0]), float(values[-1])]}
