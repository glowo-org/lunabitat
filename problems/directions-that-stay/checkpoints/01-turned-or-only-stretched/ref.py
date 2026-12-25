from fractions import Fraction


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def factor(v, image):
    """The number lambda with image = lambda v, or None when the image has left the line of v."""
    if v[0] * image[1] - v[1] * image[0] != 0:
        return None
    k = 0 if v[0] else 1
    return Fraction(image[k], v[k])


def answer(p):
    """A u and A w, and the factor of the arrow whose image is a multiple of it."""
    A, u, w = p["A"], p["u"], p["w"]
    Au, Aw = apply(A, u), apply(A, w)
    lam = factor(u, Au)
    if lam is None:
        lam = factor(w, Aw)
    return {"Au": Au, "Aw": Aw, "lam": float(lam)}
