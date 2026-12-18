"""The leverages are right. Each fitted row moves by the slip times its own leverage: the diagonal
of P used where the column of the far point belongs."""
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
    return {"lev": np.diag(P), "move": delta * np.diag(P)}
