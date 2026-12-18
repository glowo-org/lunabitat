"""The centred column alone: (x_i - mean)(x_j - mean) / S, without the 1/4 of the column of ones."""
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
    c = x - x.mean()
    P = np.outer(c, c) / (c @ c)
    return {"lev": np.diag(P), "move": delta * P[:, far]}
