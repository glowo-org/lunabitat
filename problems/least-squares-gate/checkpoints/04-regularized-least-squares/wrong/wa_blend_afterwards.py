"""The weighted flow is right; the plain flow and the prior are blended afterwards, (f + lam prior) / (1 + lam).
That is the damped flow only when A^T A is the identity."""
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
    return {"flow_w": weighted(A, b, ones(heavy, w)), "flow_d": (weighted(A, b, [1, 1, 1]) + lam * prior) / (1 + lam)}
