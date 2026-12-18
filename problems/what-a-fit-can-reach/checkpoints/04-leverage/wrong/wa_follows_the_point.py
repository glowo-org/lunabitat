"""The leverages are right. The fit is taken to follow the far point all the way and to stay where
it was at the other three: the slip itself, typed for what the fit moves."""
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
    move = np.zeros(len(x))
    move[far] = delta
    return {"lev": np.diag(_hat(x)), "move": move}
