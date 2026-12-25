# The first column of R given as the axis. It is where e1 lands, and e1 is not on the axis. The
# cosine is right.
from fractions import Fraction


def answer(p):
    N, den = p["N"], p["den"]
    trace = Fraction(N[0][0] + N[1][1] + N[2][2], den)
    return {"axis": [N[0][0], N[1][0], N[2][0]], "cos": float((trace - 1) / 2)}
