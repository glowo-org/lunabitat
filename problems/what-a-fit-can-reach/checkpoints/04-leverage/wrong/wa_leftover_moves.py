"""The leverages are right. What the four leftovers move by, (I - P) times the slip, is typed for
what the fitted rows move by."""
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
    return {"lev": np.diag(P), "move": delta * (np.eye(len(x)) - P)[:, far]}
