import math


def cross(u, w):
    return [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]


def answer(p):
    plane = p["plane"]
    P = plane["P"]
    mean = [sum(r[k] for r in P) / len(P) for k in range(3)]
    n = cross(plane["u"], plane["w"])           # at a right angle to the two given eigenvectors
    size = math.sqrt(sum(v * v for v in n))
    n = [v / size for v in n]
    if n[2] < 0:
        n = [-v for v in n]
    distances = [sum(n[k] * (r[k] - mean[k]) for k in range(3)) for r in P]
    rms = math.sqrt(sum(t * t for t in distances) / len(P))
    return {"normal": n, "d": sum(n[k] * mean[k] for k in range(3)), "rms": rms}
