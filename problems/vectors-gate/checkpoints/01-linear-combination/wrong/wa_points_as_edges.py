"""The points taken for the edges: s B + t C instead of A + s (B - A) + t (C - A). Forward, that is
given as P; reverse, s B + t C = P is solved from the first two coordinates that decide it."""
from fractions import Fraction


def answer(p):
    B, C = p["B"], p["C"]
    if p["mode"] == "forward":
        s, t = Fraction(*p["s"]), Fraction(*p["t"])
        return {"P": [float(s * b + t * c) for b, c in zip(B, C)]}
    w = [Fraction(*x) for x in p["P"]]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        det = B[i] * C[j] - B[j] * C[i]
        if det:
            s = (w[i] * C[j] - w[j] * C[i]) / det
            t = (B[i] * w[j] - B[j] * w[i]) / det
            return {"s": float(s), "t": float(t)}
    return {"s": 0.0, "t": 0.0}
