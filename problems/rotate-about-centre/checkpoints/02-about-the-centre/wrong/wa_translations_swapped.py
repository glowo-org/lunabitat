# The three matrices are the right ones, multiplied in the order in which the steps are spoken:
# T(-c) R T(c). That shifts by +c first and by -c last: a turn about the point -c, whose last
# column is R c - c, the opposite of the right one.
from fractions import Fraction


def product(X, Y):
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*Y)] for row in X]


def translation(v):
    return [[1, 0, v[0]], [0, 1, v[1]], [0, 0, 1]]


def answer(p):
    about = p["about"]
    c, s = Fraction(about["cn"], about["den"]), Fraction(about["sn"], about["den"])
    centre = about["c"]
    R = [[c, -s, 0], [s, c, 0], [0, 0, 1]]
    M = product(translation([-centre[0], -centre[1]]), product(R, translation(centre)))
    return {"M": [[float(v) for v in row] for row in M]}
