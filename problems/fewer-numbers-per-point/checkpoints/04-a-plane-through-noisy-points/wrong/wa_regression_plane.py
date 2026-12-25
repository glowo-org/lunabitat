# The plane z = a x + b y + c is fitted by least squares, as in "The Line Nobody Is On": the errors are
# measured along z only, so the normal is another one. The distances are then taken at a right angle to it.
import math


def answer(p):
    P = p["plane"]["P"]
    mean = [sum(r[k] for r in P) / len(P) for k in range(3)]
    D = [[r[k] - mean[k] for k in range(3)] for r in P]
    xx, xy, yy, xz, yz = (sum(d[i] * d[j] for d in D) for i, j in ((0, 0), (0, 1), (1, 1), (0, 2), (1, 2)))
    det = xx * yy - xy * xy
    a, b = (xz * yy - yz * xy) / det, (yz * xx - xz * xy) / det
    size = math.sqrt(a * a + b * b + 1)
    n = [-a / size, -b / size, 1 / size]
    rms = math.sqrt(sum(sum(n[k] * d[k] for k in range(3)) ** 2 for d in D) / len(D))
    return {"normal": n, "d": sum(n[k] * mean[k] for k in range(3)), "rms": rms}
