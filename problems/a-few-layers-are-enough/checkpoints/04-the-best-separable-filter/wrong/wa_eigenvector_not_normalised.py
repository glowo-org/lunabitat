# lam a a^T with the eigenvector in whole numbers as the page gives it, not divided by a . a: every
# entry of the layer is a . a times too large.
from fractions import Fraction


def eigen(K, v):
    Kv = [sum(K[i][j] * v[j] for j in range(3)) for i in range(3)]
    n = sum(x * x for x in v)
    return Fraction(sum(x * y for x, y in zip(Kv, v)), n), n


def layer(lam, v, n):
    return [[float(lam * v[i] * v[j] / n) for j in range(3)] for i in range(3)]


def answer(p):
    K, a, b = p["kernel"]["K"], p["kernel"]["a"], p["kernel"]["b"]
    (la, na), (lb, nb) = eigen(K, a), eigen(K, b)
    (lam, n, v), other = ((la, na, a), lb) if abs(la) > abs(lb) else ((lb, nb, b), la)
    return {"K1": layer(lam, v, 1), "err": float(abs(other))}
