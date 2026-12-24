import numpy as np


def answer(p):
    c = p["corner"]
    A, b = np.array(c["g"], float), -np.array(c["it"], float)
    N, r = A.T @ A, A.T @ b                      # every pixel counts once here
    plain = np.linalg.solve(N, r)
    damped = np.linalg.solve(N + c["lam"] * np.eye(2), r)

    def sse(f):
        # the leftovers of the three pixels only: the penalty lam |f|^2 is not part of the fit
        return float(np.sum((b - A @ f) ** 2))

    return {"flow": damped, "sse_plain": sse(plain), "sse_damped": sse(damped)}
