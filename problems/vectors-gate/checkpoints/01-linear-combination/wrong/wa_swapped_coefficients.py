"""Each coefficient on the other edge: s with C - A and t with B - A. Forward, that is another
point; reverse, the two numbers are found and typed the wrong way round."""
from fractions import Fraction


def answer(p):
    A, B, C = p["A"], p["B"], p["C"]
    e1 = [b - a for a, b in zip(A, B)]
    e2 = [c - a for a, c in zip(A, C)]
    if p["mode"] == "forward":
        s, t = Fraction(*p["s"]), Fraction(*p["t"])
        return {"P": [float(a + t * x + s * y) for a, x, y in zip(A, e1, e2)]}
    w = [Fraction(*x) - a for x, a in zip(p["P"], A)]
    det = e1[0] * e2[1] - e1[1] * e2[0]
    s = (w[0] * e2[1] - w[1] * e2[0]) / det
    t = (e1[0] * w[1] - e1[1] * w[0]) / det
    return {"s": float(t), "t": float(s)}
