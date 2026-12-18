"""The shortcut through the normal n = a1 x a2, stopped one step early: n n^T / n.n is the
projection onto the normal. It was not subtracted from I, so p and e change places too."""
import numpy as np


def answer(p):
    A, b = np.array(p["two"]["A"], float), np.array(p["two"]["b"], float)
    n = np.cross(A[:, 0], A[:, 1])
    P = np.outer(n, n) / (n @ n)
    return {"P": P, "p": P @ b, "e": b - P @ b}
