from fractions import Fraction


def answer(p):
    """Forward: P = A + s (B - A) + t (C - A), coordinate by coordinate.
    Reverse: the x and y coordinates of P - A are two equations in s and t (Cramer's rule), and
    the z coordinate agrees with them because P is in the plane."""
    A, B, C = p["A"], p["B"], p["C"]
    e1 = [b - a for a, b in zip(A, B)]
    e2 = [c - a for a, c in zip(A, C)]
    if p["mode"] == "forward":
        s, t = Fraction(*p["s"]), Fraction(*p["t"])
        return {"P": [float(a + s * x + t * y) for a, x, y in zip(A, e1, e2)]}
    w = [Fraction(*x) - a for x, a in zip(p["P"], A)]
    det = e1[0] * e2[1] - e1[1] * e2[0]
    s = (w[0] * e2[1] - w[1] * e2[0]) / det
    t = (e1[0] * w[1] - e1[1] * w[0]) / det
    assert s * e1[2] + t * e2[2] == w[2]
    return {"s": float(s), "t": float(t)}
