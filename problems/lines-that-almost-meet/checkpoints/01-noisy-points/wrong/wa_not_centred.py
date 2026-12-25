# The pixels stacked as they are, without subtracting the centroid: the eigenvector of P^T P for its
# smallest eigenvalue as the normal, and the two eigenvalues as the sums. The line is still put through
# the centroid, as the page says.
import numpy as np


def answer(p):
    P = np.array(p["pts"], dtype=float)
    centroid = P.mean(axis=0)
    values, vectors = np.linalg.eigh(P.T @ P)
    n = vectors[:, 0]
    return {"line": [float(n[0]), float(n[1]), float(-n @ centroid)], "sums": [float(values[0]), float(values[-1])]}
