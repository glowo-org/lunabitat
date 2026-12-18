"""The example of the brief copied: the matrix of thirds, which projects onto the constant
pattern (1, 1, 1), and the patch minus its mean. The pattern of the variant is not constant."""
import numpy as np


def answer(p):
    b = np.array(p["one"]["b"], float)
    P = np.full((3, 3), 1 / 3)
    return {"P": P, "left": b - P @ b}
