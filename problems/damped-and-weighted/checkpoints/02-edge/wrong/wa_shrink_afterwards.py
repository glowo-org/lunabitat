# "Solve, then shrink": the normal flow divided by 1 + lam. That is the damped flow only when A^T A
# is the identity.
import numpy as np


def _window(p):
    """A and b of the edge window: row i of A is the gradient of pixel i, b_i = -I_t."""
    e = p["edge"]
    return np.array(e["g"], float), -np.array(e["it"], float)


def _right(p):
    A, b = _window(p)
    return np.linalg.lstsq(A, b, rcond=None)[0], np.linalg.solve(A.T @ A + p["edge"]["lam"] * np.eye(2), A.T @ b)


def answer(p):
    normal, _ = _right(p)
    return {"normal": normal, "flow": normal / (1 + p["edge"]["lam"])}
