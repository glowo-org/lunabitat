# The first principal direction is taken for the normal: of the two given eigenvectors, the one with
# the larger eigenvalue. That plane cuts through the board at a right angle.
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
    plane = p["plane"]
    best = None
    for v in (plane["u"], plane["w"]):
        mean, n, dist = fit(plane, v)
        spread = sum(t * t for t in dist) / len(dist)
        if best is None or spread > best[0]:
            best = (spread, mean, n)
    spread, mean, n = best
    return {"normal": n, "d": sum(n[k] * mean[k] for k in range(3)), "rms": math.sqrt(spread)}
