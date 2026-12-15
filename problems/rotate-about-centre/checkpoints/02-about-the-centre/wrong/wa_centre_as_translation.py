# "A turn about c": the rotation block with the centre itself in the last column, [R | c]. That is
# T(c) R, a turn about the origin followed by a shift by c: the first step, which brings the
# centre to the origin, is missing.
from fractions import Fraction


def answer(p):
    about = p["about"]
    c, s = Fraction(about["cn"], about["den"]), Fraction(about["sn"], about["den"])
    centre = about["c"]
    return {"M": [[float(c), float(-s), centre[0]], [float(s), float(c), centre[1]], [0, 0, 1]]}
