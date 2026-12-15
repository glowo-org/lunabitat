from fractions import Fraction


def product(X, Y):
    """Entry (i, j) is row i of X dotted with column j of Y."""
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*Y)] for row in X]


def translation(v):
    return [[1, 0, v[0]], [0, 1, v[1]], [0, 0, 1]]


def answer(p):
    """Shift the centre to the origin, turn, shift back: the first step stands on the right,
    M = T(c) R T(-c). (Its last column comes out as c - R c.)"""
    about = p["about"]
    c, s = Fraction(about["cn"], about["den"]), Fraction(about["sn"], about["den"])
    centre = about["c"]
    R = [[c, -s, 0], [s, c, 0], [0, 0, 1]]
    M = product(translation(centre), product(R, translation([-centre[0], -centre[1]])))
    return {"M": [[float(v) for v in row] for row in M]}
