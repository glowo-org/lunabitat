# Each normal equation divided by its common factor first, and lambda added to what is left: the damping
# then counts too much. The normal flow is right.
import math

import numpy as np


def answer(p):
    e = p["edge"]
    A, b = np.array(e["g"], int), -np.array(e["it"], int)
    rows = np.column_stack([A.T @ A, A.T @ b])
    rows = np.array([row / math.gcd(*(abs(int(v)) for v in row)) for row in rows])
    normal = np.linalg.lstsq(A.astype(float), b.astype(float), rcond=None)[0]
    return {"normal": normal, "flow": np.linalg.solve(rows[:, :2] + e["lam"] * np.eye(2), rows[:, 2])}
