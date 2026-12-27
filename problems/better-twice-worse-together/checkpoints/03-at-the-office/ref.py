from fractions import Fraction as F


def answer(p):
    printed, hand = p["office"]
    return {"fair": [float(F(printed * s1 + hand * s2, 100 * (printed + hand))) for s1, s2 in (p["A"], p["B"])]}
