"""Two unknowns, so two equations: the equations of pixels 1 and 2 are solved exactly and pixel 3
is left out. The leftovers and their sum of squares are those of that flow."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    flow = np.linalg.solve(A[:2], b[:2])
    e = b - A @ flow
    return {"flow": flow, "e": e, "sse": float(e @ e)}
