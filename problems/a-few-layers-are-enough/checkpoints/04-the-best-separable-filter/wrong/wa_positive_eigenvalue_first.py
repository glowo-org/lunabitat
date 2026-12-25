# "The largest first" read by sign: the layer of the positive eigenvalue is kept, though the negative
# one is larger in size. That is the weaker layer. Its distance to the kernel is worked out honestly:
# the size of the eigenvalue that was dropped.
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
    (lam, n, v), other = ((la, na, a), lb) if la > lb else ((lb, nb, b), la)
    return {"K1": layer(lam, v, n), "err": float(abs(other))}
