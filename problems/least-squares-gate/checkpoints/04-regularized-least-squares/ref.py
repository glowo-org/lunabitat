import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["later"], float)
    w = np.ones(3)
    w[p["heavy"]] = p["w"]                       # one pixel counts w times: in both sums
    flow_w = np.linalg.solve(A.T @ (w[:, None] * A), A.T @ (w * b))
    lam, prior = p["lam"], np.array(p["prior"], float)
    # every pixel counts once again; two made-up equations of weight lam say "f = prior"
    flow_d = np.linalg.solve(A.T @ A + lam * np.eye(2), A.T @ b + lam * prior)
    return {"flow_w": flow_w, "flow_d": flow_d}
