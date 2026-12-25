# d is computed with the whole normal as it comes out of the cross product, divided by the common
# factor of its entries, and not with the unit normal.
import math


def cross(u, w):
    return [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]


def fit(plane, normal=None):
    """The mean, the unit normal with a positive last entry (the cross product of the two given
    eigenvectors unless another vector is handed over) and the six signed distances from the plane
    through the mean."""
    P = plane["P"]
    mean = [sum(r[k] for r in P) / len(P) for k in range(3)]
    n = normal or cross(plane["u"], plane["w"])
    size = math.sqrt(sum(v * v for v in n))
    n = [v / size for v in n]
    if n[2] < 0:
        n = [-v for v in n]
    return mean, n, [sum(n[k] * (r[k] - mean[k]) for k in range(3)) for r in P]


def right(p):
    mean, n, dist = fit(p["plane"])
    return {"normal": n, "d": sum(n[k] * mean[k] for k in range(3)), "rms": math.sqrt(sum(t * t for t in dist) / len(dist))}


def answer(p):
    out = right(p)
    out["d"] = out["d"] * p["plane"]["den"]
    return out
