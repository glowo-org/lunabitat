# The eigenvector left as elimination gives it, in whole numbers such as (2, 1), and never divided
# by its length: a^2 + b^2 is not 1, so a x + b y + c is not a distance.
import numpy as np


def answer(p):
    P = np.array(p["pts"], dtype=float)
    centroid = P.mean(axis=0)
    D = P - centroid
    values, vectors = np.linalg.eigh(D.T @ D)
    n = vectors[:, 0]
    n = n / np.abs(n).min()  # the smaller entry becomes 1
    return {"line": [float(n[0]), float(n[1]), float(-n @ centroid)], "sums": [float(values[0]), float(values[-1])]}
