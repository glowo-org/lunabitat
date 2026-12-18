"""The column x alone, as for a line y = m x through the origin: x_i x_j / sum of x^2."""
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
    P = np.outer(x, x) / (x @ x)
    return {"lev": np.diag(P), "move": delta * P[:, far]}
