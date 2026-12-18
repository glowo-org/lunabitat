import numpy as np


def answer(p):
    a, b = np.array(p["one"]["a"], float), np.array(p["one"]["b"], float)
    # the projection onto the line of a: (a a^T) / (a . a), a matrix that does not know b
    P = np.outer(a, a) / (a @ a)
    return {"P": P, "left": b - P @ b}
