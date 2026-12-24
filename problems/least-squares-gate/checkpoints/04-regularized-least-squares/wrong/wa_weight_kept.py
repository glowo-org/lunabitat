"""The weighted flow is right; the damped flow keeps the weight of the heavy pixel, where every pixel
counts once again: (A^T W A + lam I) f = A^T W b + lam prior."""
import numpy as np


def given(p):
    A, b = np.array(p["g"], float), -np.array(p["later"], float)
    return A, b, p["heavy"], p["w"], p["lam"], np.array(p["prior"], float)


def weighted(A, b, weights):
    w = np.array(weights, float)
    return np.linalg.solve(A.T @ (w[:, None] * A), A.T @ (w * b))


def damped(A, b, lam, prior):
    return np.linalg.solve(A.T @ A + lam * np.eye(2), A.T @ b + lam * prior)


def ones(heavy, value, rest=1.0):
    return [value if i == heavy else rest for i in range(3)]


def answer(p):
    A, b, heavy, w, lam, prior = given(p)
    W = np.diag(ones(heavy, float(w)))
    return {"flow_w": weighted(A, b, ones(heavy, w)),
            "flow_d": np.linalg.solve(A.T @ W @ A + lam * np.eye(2), A.T @ W @ b + lam * prior)}
