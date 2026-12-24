"""The flow whose distances to the three lines have the smallest sum of squares: every row is scaled to
a gradient of length 1 first. A leftover is the distance times the length of the gradient, so this is
another flow. Its leftovers and their sum of squares are those of that flow."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    size = np.linalg.norm(A, axis=1)
    flow = np.linalg.lstsq(A / size[:, None], b / size, rcond=None)[0]
    e = b - A @ flow
    return {"flow": flow, "e": e, "sse": float(e @ e)}
