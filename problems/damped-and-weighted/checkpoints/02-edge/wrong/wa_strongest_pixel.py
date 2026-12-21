# The line of the pixel with the strongest gradient taken for the whole window (the first such
# pixel), the other two ignored. The damped flow is right.
import math

import numpy as np


def _window(p):
    """A and b of the edge window: row i of A is the gradient of pixel i, b_i = -I_t."""
    e = p["edge"]
    return np.array(e["g"], float), -np.array(e["it"], float)


def _across(A):
    """The direction n across the edge in whole numbers, and the multiples k with gradient i = k_i n."""
    k = np.array([math.gcd(abs(int(x)), abs(int(y))) for x, y in A], float)
    return A[0] / k[0], k


def _right(p):
    A, b = _window(p)
    return np.linalg.lstsq(A, b, rcond=None)[0], np.linalg.solve(A.T @ A + p["edge"]["lam"] * np.eye(2), A.T @ b)


def answer(p):
    A, b = _window(p)
    n, k = _across(A)
    i = int(np.argmax(k))
    return {"normal": b[i] / k[i] * n / (n @ n), "flow": _right(p)[1]}
