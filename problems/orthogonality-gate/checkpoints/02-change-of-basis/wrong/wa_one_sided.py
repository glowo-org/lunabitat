# Only the way out of the marker: E D for the map (nothing turns the offset into marker coordinates
# first), and E w for the vector, which is the vector in pixels.
import numpy as np


def givens(p):
    """E and F with the edges of the two markers as their columns, the map D on the marker, and the
    coordinates w of the vector in the basis of E."""
    E = np.column_stack([p["e1"], p["e2"]]).astype(float)
    F = np.column_stack([p["f1"], p["f2"]]).astype(float)
    return E, F, np.array(p["map"]["D"], float), np.array(p["w"], float)


def answer(p):
    E, F, D, w = givens(p)
    return {"M": E @ D, "c2": E @ w}
