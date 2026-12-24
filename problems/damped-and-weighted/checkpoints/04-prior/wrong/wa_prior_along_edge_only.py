# The least-squares flow nearest to the prior, as if lam were 0: the prior fills the direction
# along the edge and is given no say across it.
import numpy as np


def _window(p):
    """A and b of the edge window: row i of A is the gradient of pixel i, b_i = -I_t."""
    e = p["edge"]
    return np.array(e["g"], float), -np.array(e["it"], float)


def answer(p):
    A, b = _window(p)
    e = p["edge"]
    lam, prior = e["lam_prior"], np.array(e["prior"], float)
    N, r = A.T @ A, A.T @ b
    return {"flow": prior + np.linalg.lstsq(A, b - A @ prior, rcond=None)[0]}
