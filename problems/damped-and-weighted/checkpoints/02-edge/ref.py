import numpy as np


def answer(p):
    e = p["edge"]
    A, b = np.array(e["g"], float), -np.array(e["it"], float)
    N, r = A.T @ A, A.T @ b
    # A^T A has no inverse here: the least-squares flows fill a line, and lstsq returns the shortest
    normal = np.linalg.lstsq(A, b, rcond=None)[0]
    # damping: two made-up pixels, "u = 0" and "v = 0", each with the weight lam, add lam to the diagonal
    flow = np.linalg.solve(N + e["lam"] * np.eye(2), r)
    return {"normal": normal, "flow": flow}
