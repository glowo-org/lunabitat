# The edges written as the rows of E and of F, not as their columns: the transposed matrices
# everywhere.
import numpy as np


def givens(p):
    """E and F with the edges of the two markers as their columns, the map D on the marker, and the
    coordinates w of the vector in the basis of E."""
    E = np.column_stack([p["e1"], p["e2"]]).astype(float)
    F = np.column_stack([p["f1"], p["f2"]]).astype(float)
    return E, F, np.array(p["map"]["D"], float), np.array(p["w"], float)


def answer(p):
    E, F, D, w = givens(p)
    return {"M": E.T @ D @ np.linalg.inv(E.T), "c2": np.linalg.inv(F.T) @ E.T @ w}
