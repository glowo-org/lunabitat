"""The walk started at the origin instead of at A. Forward, s (B - A) + t (C - A) is given as P,
without A added. Reverse, s (B - A) + t (C - A) = P is solved from the x and y coordinates,
without A taken away from P first."""
from fractions import Fraction


def answer(p):
    A, B, C = p["A"], p["B"], p["C"]
    e1 = [b - a for a, b in zip(A, B)]
    e2 = [c - a for a, c in zip(A, C)]
    if p["mode"] == "forward":
        s, t = Fraction(*p["s"]), Fraction(*p["t"])
        return {"P": [float(s * x + t * y) for x, y in zip(e1, e2)]}
    w = [Fraction(*x) for x in p["P"]]
    det = e1[0] * e2[1] - e1[1] * e2[0]
    s = (w[0] * e2[1] - w[1] * e2[0]) / det
    t = (e1[0] * w[1] - e1[1] * w[0]) / det
    return {"s": float(s), "t": float(t)}
