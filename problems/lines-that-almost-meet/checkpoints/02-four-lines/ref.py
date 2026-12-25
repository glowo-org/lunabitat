import numpy as np


def smallest(A):
    """A^T A and its unit eigenvector for the smallest eigenvalue: the unit p with the smallest |A p|."""
    A = np.array(A, dtype=float)
    G = A.T @ A
    values, vectors = np.linalg.eigh(G)  # eigenvalues from small to large
    return G, vectors[:, 0]


def answer(p):
    G, v = smallest(p["A"])
    misses = np.array(p["A"], dtype=float) @ v  # what each line leaves of its equation
    return {"G": G.tolist(), "vp": [float(v[0] / v[2]), float(v[1] / v[2])], "misses": misses.tolist()}
