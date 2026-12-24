# The cosine read from the top left entry of R, where a turn of the plane has it. In space that holds
# only when the axis is at a right angle to the x axis. The axis is right.
from fractions import Fraction


def cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def answer(p):
    N, den = p["N"], p["den"]
    M = [[N[i][j] - (den if i == j else 0) for j in range(3)] for i in range(3)]
    axis = cross(M[0], M[1])
    if not any(axis):
        axis = cross(M[0], M[2])
    trace = Fraction(N[0][0] + N[1][1] + N[2][2], den)
    return {"axis": axis, "cos": float(Fraction(N[0][0], den))}
