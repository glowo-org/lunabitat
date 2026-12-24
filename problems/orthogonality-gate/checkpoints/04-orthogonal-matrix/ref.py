import numpy as np


def rotation(p):
    """The rotation of checkpoint 3, from the givens: Gram-Schmidt on a1, a2 and a cross product."""
    a1, a2 = np.array(p["a1"], float), np.array(p["a2"], float)
    q1 = a1 / np.linalg.norm(a1)
    u2 = a2 - (q1 @ a2) * q1
    q2 = u2 / np.linalg.norm(u2)
    return np.column_stack([q1, q2, np.cross(q1, q2)])


def answer(p):
    """R leads from marker coordinates into camera coordinates, and its transpose leads back.

    Mode "into", X_c = R X_m + t: the camera is the point with X_c = 0, so its place is -R^T t; a
    point comes back by taking t off first, then turning: R^T (P - t).
    Mode "centre", X_c = R (X_m - C): the marker's corner is the point with X_m = 0, so it is -R C in
    camera coordinates; a point comes back by turning first, then adding C: R^T P + C."""
    R = rotation(p)
    v, P = np.array(p["pose"]["v"], float), np.array(p["pose"]["P"], float)
    if p["pose"]["mode"] == "into":
        return {"origin": -R.T @ v, "point": R.T @ (P - v)}
    return {"origin": -R @ v, "point": R.T @ P + v}
