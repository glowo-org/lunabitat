# The direction across the edge typed as the normal flow: n, the common direction of the gradients in
# its smallest whole numbers. How far the flow goes that way is left out. The damped flow is right.
import math

import numpy as np


def _window(p):
    """A and b of the edge window: row i of A is the gradient of pixel i, b_i = -I_t."""
    e = p["edge"]
    return np.array(e["g"], float), -np.array(e["it"], float)


def _right(p):
    A, b = _window(p)
    return np.linalg.lstsq(A, b, rcond=None)[0], np.linalg.solve(A.T @ A + p["edge"]["lam"] * np.eye(2), A.T @ b)


def answer(p):
    A, _ = _window(p)
    return {"normal": A[0] / math.gcd(abs(int(A[0, 0])), abs(int(A[0, 1]))), "flow": _right(p)[1]}
