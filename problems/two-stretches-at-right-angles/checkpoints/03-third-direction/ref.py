from fractions import Fraction


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def answer(p):
    """T is symmetric, so its third eigenvector is perpendicular to the two that are given: their
    cross product (u1 and u2 are three times the unit vectors; the length does not matter). Each
    eigenvalue is read from T q = lambda q, and the flow is q3 scaled to a last entry of 1."""
    T = p["T"]
    q3 = cross(p["u1"], p["u2"])
    lams = []
    for q in (p["u1"], p["u2"], q3):
        Tq = [sum(T[i][j] * q[j] for j in range(3)) for i in range(3)]
        lam = Fraction(Tq[2], q[2])
        assert all(Tq[i] == lam * q[i] for i in range(3))
        lams.append(float(lam))
    return {"q3": q3, "lams": lams, "flow": [q3[0] / q3[2], q3[1] / q3[2]]}
