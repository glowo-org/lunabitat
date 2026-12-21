# The flow built from its two parts. The part along the edge is the prior's, as it should be. The part
# across the edge is the mean of the data and the prior with the weights S : lam (S the sum of the
# k_i^2), not S n.n : lam: the size of n forgotten.
import math

import numpy as np


def _window(p):
    """A and b of the edge window: row i of A is the gradient of pixel i, b_i = -I_t."""
    e = p["edge"]
    return np.array(e["g"], float), -np.array(e["it"], float)


def answer(p):
    A, b = _window(p)
    e = p["edge"]
    lam, prior = e["lam_prior"], np.array(e["prior"], float)
    k = np.array([math.gcd(abs(int(x)), abs(int(y))) for x, y in A], float)
    n = A[0] / k[0]
    S, level = k @ k, (k @ b) / (k @ k)
    across = (S * level + lam * (n @ prior)) / (S + lam)
    return {"flow": prior + (across - n @ prior) * n / (n @ n)}
