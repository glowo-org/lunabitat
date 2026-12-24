"""The leftovers are typed as fitted minus measured, A f - b. The flow and the sum of squares are right."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    flow = np.linalg.solve(A.T @ A, A.T @ b)
    e = b - A @ flow
    return {"flow": flow, "e": -e, "sse": float(e @ e)}
