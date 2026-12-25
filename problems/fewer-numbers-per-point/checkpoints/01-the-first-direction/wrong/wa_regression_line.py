# The direction of the least-squares line b = m a + c, which measures the errors along b only: (C_00, C_01).
# The variance and the share are taken along that direction.
import math


def covariance(P):
    n = len(P)
    mean = [sum(r[k] for r in P) / n for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    return [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]


def answer(p):
    C = covariance(p["cloud"]["P"])
    size = math.hypot(C[0][0], C[0][1])
    d = [C[0][0] / size, C[0][1] / size]
    var = sum(d[i] * C[i][j] * d[j] for i in (0, 1) for j in (0, 1))
    return {"pc1": d, "var1": var, "share": var / (C[0][0] + C[1][1])}
