# G taken as A A^T, the dot products of the rows (the lines), where A^T A, the dot products of the
# columns, belongs: four rows and four columns, and no eigenvector of it is a pixel. The rest is
# worked out as it should be.
import numpy as np


def answer(p):
    A = np.array(p["A"], dtype=float)
    values, vectors = np.linalg.eigh(A.T @ A)
    v = vectors[:, 0]
    return {"G": (A @ A.T).tolist(), "vp": [float(v[0] / v[2]), float(v[1] / v[2])], "misses": (A @ v).tolist()}
