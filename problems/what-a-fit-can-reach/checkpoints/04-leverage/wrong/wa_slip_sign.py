"""The leverages are right. The moves have the wrong sign: a slip down the image, where y grows, is
taken for a move up."""
import numpy as np


def answer(p):
    line = p["line"]
    x = np.array(line["xs"], float)
    A = np.column_stack([x, np.ones(len(x))])
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    return {"lev": np.diag(P), "move": -line["delta"] * P[:, line["far"]]}
