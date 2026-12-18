import numpy as np


def answer(p):
    line = p["line"]
    x = np.array(line["xs"], float)
    # the line fit y = m x + q has the columns x and 1; its fitted rows are P y
    A = np.column_stack([x, np.ones(len(x))])
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    # the leverages are the diagonal of P; a slip of one row moves the fit by that column of P
    return {"lev": np.diag(P), "move": line["delta"] * P[:, line["far"]]}
