# The factors written in the order in which the steps are spoken: "first the stretch, then the
# rotation" becomes S R, and "first the rotation, then the stretch" becomes R S. Each matrix is the
# one of the other pipeline. The two landing points are right (found step by step, on the point).
from fractions import Fraction


def product(X, Y):
    return [[float(sum(a * b for a, b in zip(row, column))) for column in zip(*Y)] for row in X]


def apply(X, v):
    return [sum(a * b for a, b in zip(row, v)) for row in X]


def answer(p):
    two = p["two"]
    c, s = Fraction(two["cn"], two["den"]), Fraction(two["sn"], two["den"])
    S, R, K = two["S"], [[c, -s], [s, c]], two["K"]
    stretch_first, rotation_first = product(S, R), product(R, S)          # the slip: S R for "S, then R"
    M1, M2 = (stretch_first, rotation_first) if two["first"] == "stretch" else (rotation_first, stretch_first)
    stretched_then_turned = [float(v) for v in apply(R, apply(S, K))]
    turned_then_stretched = [float(v) for v in apply(S, apply(R, K))]
    k1, k2 = ((stretched_then_turned, turned_then_stretched) if two["first"] == "stretch"
              else (turned_then_stretched, stretched_then_turned))
    return {"M1": M1, "M2": M2, "k1": k1, "k2": k2}
