from fractions import Fraction


def product(X, Y):
    """Entry (i, j) is row i of X dotted with column j of Y."""
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*Y)] for row in X]


def apply(X, v):
    return [sum(a * b for a, b in zip(row, v)) for row in X]


def answer(p):
    """A pipeline "first F, then L" puts x at L (F x) = (L F) x: its matrix has the step that acts
    first on the right. Stretch first gives R S, rotation first gives S R."""
    two = p["two"]
    c, s = Fraction(two["cn"], two["den"]), Fraction(two["sn"], two["den"])
    S, R = two["S"], [[c, -s], [s, c]]
    stretch_first, rotation_first = product(R, S), product(S, R)
    M1, M2 = (stretch_first, rotation_first) if two["first"] == "stretch" else (rotation_first, stretch_first)
    numbers = lambda M: [[float(v) for v in row] for row in M]
    return {"M1": numbers(M1), "M2": numbers(M2),
            "k1": [float(v) for v in apply(M1, two["K"])], "k2": [float(v) for v in apply(M2, two["K"])]}
