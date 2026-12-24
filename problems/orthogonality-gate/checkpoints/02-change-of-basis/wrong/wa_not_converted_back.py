# Only the way in: D E^-1 for the map (the result stays in marker coordinates), and F^-1 w for the
# vector, as if w were given in pixels.
import numpy as np


def givens(p):
    """E and F with the edges of the two markers as their columns, the map D on the marker, and the
    coordinates w of the vector in the basis of E."""
    E = np.column_stack([p["e1"], p["e2"]]).astype(float)
    F = np.column_stack([p["f1"], p["f2"]]).astype(float)
    return E, F, np.array(p["map"]["D"], float), np.array(p["w"], float)


def answer(p):
    E, F, D, w = givens(p)
    return {"M": D @ np.linalg.inv(E), "c2": np.linalg.inv(F) @ w}
