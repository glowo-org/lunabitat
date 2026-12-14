# "There and back cancel": the shift by -c and the shift by +c are struck out against each other,
# and R is left alone with a last column of zeros. They would cancel only with nothing between
# them; with R in between, the first shift is turned before the second undoes it.
from fractions import Fraction


def answer(p):
    about = p["about"]
    c, s = Fraction(about["cn"], about["den"]), Fraction(about["sn"], about["den"])
    return {"M": [[float(c), float(-s), 0], [float(s), float(c), 0], [0, 0, 1]]}
