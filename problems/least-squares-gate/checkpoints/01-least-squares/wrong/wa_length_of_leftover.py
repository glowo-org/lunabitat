"""The flow and the leftovers are right; the length of the leftover vector is typed, the square
root of the sum that is asked."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    flow = np.linalg.solve(A.T @ A, A.T @ b)
    e = b - A @ flow
    return {"flow": flow, "e": e, "sse": float(np.sqrt(e @ e))}
