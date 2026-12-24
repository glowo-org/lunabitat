"""The three lines cross in three points, and their mean is taken for the flow: the middle of the
triangle in the picture, which is not the least-squares flow."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    corners = [np.linalg.solve(A[[i, j]], b[[i, j]]) for i, j in ((0, 1), (0, 2), (1, 2))]
    flow = np.mean(corners, axis=0)
    e = b - A @ flow
    return {"flow": flow, "e": e, "sse": float(e @ e)}
