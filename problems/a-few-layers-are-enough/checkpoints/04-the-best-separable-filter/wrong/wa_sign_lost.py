# The right eigenvalue is chosen, but its size is used in the layer as well: |lam| q q^T, as if u and v
# were the same vector. The minus sign is lost and every entry has the wrong sign. The distance is right.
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
    return {"K1": layer(abs(lam), v, n), "err": float(abs(other))}
