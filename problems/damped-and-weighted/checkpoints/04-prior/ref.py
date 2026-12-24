import numpy as np


def answer(p):
    e = p["edge"]
    A, b = np.array(e["g"], float), -np.array(e["it"], float)
    lam, prior = e["lam_prior"], np.array(e["prior"], float)
    # the made-up pixels now say "u = u_0" and "v = v_0", each with the weight lam: lam on the
    # diagonal as before, and lam times the prior on the right-hand side
    return {"flow": np.linalg.solve(A.T @ A + lam * np.eye(2), A.T @ b + lam * prior)}
