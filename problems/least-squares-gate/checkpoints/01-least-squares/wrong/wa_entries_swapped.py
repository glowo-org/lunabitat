"""The flow is right, but v is typed in the top box and u in the bottom box. The other two fields are right."""
import numpy as np


def answer(p):
    A, b = np.array(p["g"], float), -np.array(p["first"], float)
    flow = np.linalg.solve(A.T @ A, A.T @ b)
    e = b - A @ flow
    return {"flow": flow[::-1], "e": e, "sse": float(e @ e)}
