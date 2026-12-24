from fractions import Fraction


def eigen(K, v):
    """The eigenvalue of the eigenvector v of K, and v . v."""
    Kv = [sum(K[i][j] * v[j] for j in range(3)) for i in range(3)]
    n = sum(x * x for x in v)
    return Fraction(sum(x * y for x, y in zip(Kv, v)), n), n


def answer(p):
    """A symmetric kernel: its layers are lam q q^T with q a unit eigenvector, and their singular
    values are |lam|. The nearest kernel of one layer is the layer of the eigenvalue of larger size,
    and the distance to it is the size of the other eigenvalue."""
    K, a, b = p["kernel"]["K"], p["kernel"]["a"], p["kernel"]["b"]
    (la, na), (lb, nb) = eigen(K, a), eigen(K, b)
    (lam, n, v), other = ((la, na, a), lb) if abs(la) > abs(lb) else ((lb, nb, b), la)
    K1 = [[float(lam * v[i] * v[j] / n) for j in range(3)] for i in range(3)]
    return {"K1": K1, "err": float(abs(other))}
