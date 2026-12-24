# The two products are right, but the factor is read from the wrong arrow: the one that is turned.
# Only its first entry is looked at, and the ratio of the first entries is given as the factor.
from fractions import Fraction


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def answer(p):
    A, u, w = p["A"], p["u"], p["w"]
    Au, Aw = apply(A, u), apply(A, w)
    turned, image = (w, Aw) if u[0] * Au[1] - u[1] * Au[0] == 0 else (u, Au)
    return {"Au": Au, "Aw": Aw, "lam": float(Fraction(image[0], turned[0]))}
