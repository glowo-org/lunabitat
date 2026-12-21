# lam^2 on both sides: the made-up pixels given the gradients lam (1, 0) and lam (0, 1), not the
# root of lam.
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
    return {"flow": np.linalg.solve(N + lam * lam * np.eye(2), r + lam * lam * prior)}
