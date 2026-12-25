import numpy as np


def best_line(points):
    """The line with the smallest sum of squared distances at a right angle: it passes through the
    centroid, and its unit normal is the eigenvector of D^T D for the smallest eigenvalue, where the
    rows of D are the points measured from the centroid. That eigenvalue is the sum itself,
    and the largest eigenvalue is the largest sum that a line through the centroid can have."""
    P = np.array(points, dtype=float)
    centroid = P.mean(axis=0)
    D = P - centroid
    values, vectors = np.linalg.eigh(D.T @ D)  # eigenvalues from small to large
    n = vectors[:, 0]
    return [float(n[0]), float(n[1]), float(-n @ centroid)], [float(values[0]), float(values[-1])]


def answer(p):
    line, sums = best_line(p["pts"])
    return {"line": line, "sums": sums}
