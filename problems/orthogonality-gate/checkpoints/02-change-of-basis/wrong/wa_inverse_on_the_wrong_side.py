# The two conversions in each other's places, both times: E^-1 D E for the map, and E^-1 F w for the
# vector (out of the second marker and into the first, when it should be the other way round).
import numpy as np


def givens(p):
    """E and F with the edges of the two markers as their columns, the map D on the marker, and the
    coordinates w of the vector in the basis of E."""
    E = np.column_stack([p["e1"], p["e2"]]).astype(float)
    F = np.column_stack([p["f1"], p["f2"]]).astype(float)
    return E, F, np.array(p["map"]["D"], float), np.array(p["w"], float)


def answer(p):
    E, F, D, w = givens(p)
    return {"M": np.linalg.inv(E) @ D @ E, "c2": np.linalg.inv(E) @ F @ w}
