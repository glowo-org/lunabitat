import numpy as np


def answer(p):
    # one row per pixel: its gradient; the right-hand side is -I_t of frame 1
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    flow = np.linalg.solve(A.T @ A, A.T @ b)      # the normal equations
    e = b - A @ flow                              # measured minus fitted
    return {"flow": flow, "e": e, "sse": float(e @ e)}
