# b = I_t, the minus sign of I_x u + I_y v = -I_t lost: -A^T b + lam f_0 on the right-hand side. Only
# the part of the data flips, the part of the prior is right.
import numpy as np


def _window(p):
    """A and b of the edge window: row i of A is the gradient of pixel i, b_i = -I_t."""
    e = p["edge"]
    return np.array(e["g"], float), -np.array(e["it"], float)


def answer(p):
    A, b = _window(p)
    b = -b
    e = p["edge"]
    lam, prior = e["lam_prior"], np.array(e["prior"], float)
    return {"flow": np.linalg.solve(A.T @ A + lam * np.eye(2), A.T @ b + lam * prior)}
