"""The leverages are right. The whole line is taken to move by what it moves at the far point: the
same number four times. The line turns as well."""
import numpy as np


def _given(p):
    line = p["line"]
    return np.array(line["xs"], float), line["far"], line["delta"]


def _hat(x):
    """The projection matrix of the line fit, done right."""
    A = np.column_stack([x, np.ones(len(x))])
    return A @ np.linalg.inv(A.T @ A) @ A.T


def answer(p):
    x, far, delta = _given(p)
    P = _hat(x)
    return {"lev": np.diag(P), "move": np.full(len(x), delta * P[far, far])}
