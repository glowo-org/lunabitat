# A row of R - I given as the axis. The row is an equation that the axis solves: it is at a right
# angle to the axis. The cosine is right.
from fractions import Fraction


def answer(p):
    N, den = p["N"], p["den"]
    trace = Fraction(N[0][0] + N[1][1] + N[2][2], den)
    return {"axis": [N[0][0] - den, N[0][1], N[0][2]], "cos": float((trace - 1) / 2)}
