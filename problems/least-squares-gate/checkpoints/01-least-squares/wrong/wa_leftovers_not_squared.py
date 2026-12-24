"""The flow and the leftovers are right; their sizes are added up without squaring them."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    flow = np.linalg.solve(A.T @ A, A.T @ b)
    e = b - A @ flow
    return {"flow": flow, "e": e, "sse": float(np.abs(e).sum())}
