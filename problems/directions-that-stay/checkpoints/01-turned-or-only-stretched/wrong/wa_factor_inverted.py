# The right arrow, but the factor the wrong way round: by how much A x must be multiplied to give x
# back, 1 / lambda.
from fractions import Fraction


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def answer(p):
    A, u, w = p["A"], p["u"], p["w"]
    Au, Aw = apply(A, u), apply(A, w)
    kept, image = (u, Au) if u[0] * Au[1] - u[1] * Au[0] == 0 else (w, Aw)
    k = 0 if image[0] else 1
    return {"Au": Au, "Aw": Aw, "lam": float(Fraction(kept[k], image[k]))}
