# The inverse of a 2x2 matrix without the division by its determinant: the diagonal swapped, the
# other two entries with their signs changed, and nothing more.
import numpy as np


def givens(p):
    """E and F with the edges of the two markers as their columns, the map D on the marker, and the
    coordinates w of the vector in the basis of E."""
    E = np.column_stack([p["e1"], p["e2"]]).astype(float)
    F = np.column_stack([p["f1"], p["f2"]]).astype(float)
    return E, F, np.array(p["map"]["D"], float), np.array(p["w"], float)


def answer(p):
    E, F, D, w = givens(p)
    adj_E, adj_F = np.linalg.inv(E) * np.linalg.det(E), np.linalg.inv(F) * np.linalg.det(F)
    return {"M": E @ D @ adj_E, "c2": adj_F @ E @ w}
