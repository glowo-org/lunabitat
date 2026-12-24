"""The flow and the leftovers are right; the squares of the fitted values A f are added up, not
those of the leftovers."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    flow = np.linalg.solve(A.T @ A, A.T @ b)
    fitted = A @ flow
    return {"flow": flow, "e": b - fitted, "sse": float(fitted @ fitted)}
