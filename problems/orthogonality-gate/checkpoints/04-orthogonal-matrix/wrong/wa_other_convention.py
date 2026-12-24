"""The pose read in the other form: t taken for the camera's place C, or C for the translation t,
and the formulas of that form applied."""
import numpy as np


def givens(p):
    """The rotation of checkpoint 3 (Gram-Schmidt on a1, a2 and a cross product), whether the pose
    leads into the camera with a translation t (X_c = R X_m + t) or holds the camera's place C
    (X_c = R (X_m - C)), that vector, and the point P in camera coordinates."""
    a1, a2 = np.array(p["a1"], float), np.array(p["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    R = np.column_stack([q1, q2, np.cross(q1, q2)])
    return R, p["pose"]["mode"] == "into", np.array(p["pose"]["v"], float), np.array(p["pose"]["P"], float)


def answer(p):
    R, into, v, P = givens(p)
    if into:
        return {"origin": -R @ v, "point": R.T @ P + v}
    return {"origin": -R.T @ v, "point": R.T @ (P - v)}
