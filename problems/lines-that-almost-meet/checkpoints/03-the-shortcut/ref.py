import numpy as np


def fixed_last_entry(A):
    """Ordinary least squares for p = (x, y, 1): the normal equations use the top left 2x2 block of
    A^T A and its last column."""
    A = np.array(A, dtype=float)
    G = A.T @ A
    return np.linalg.solve(G[:2, :2], -G[:2, 2])


def smallest_unit_vector(B):
    """The unit p with the smallest |B p|: the eigenvector of B^T B for its smallest eigenvalue."""
    B = np.array(B, dtype=float)
    values, vectors = np.linalg.eigh(B.T @ B)
    return vectors[:, 0]


def answer(p):
    return {"vp_fixed": fixed_last_entry(p["A"]).tolist(), "p_far": smallest_unit_vector(p["B"]).tolist()}
