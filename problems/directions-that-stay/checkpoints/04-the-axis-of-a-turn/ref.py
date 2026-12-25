from fractions import Fraction


def cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def answer(p):
    """The axis is the null space of R - I. That matrix has rank 2, so a vector at a right angle to two
    of its rows is at a right angle to all three: their cross product. In a basis with the axis as
    its third vector the matrix of the turn has the diagonal cos, cos, 1, and the trace is the same
    in every basis: cos = (trace - 1) / 2."""
    N, den = p["N"], p["den"]
    M = [[N[i][j] - (den if i == j else 0) for j in range(3)] for i in range(3)]  # den (R - I)
    axis = cross(M[0], M[1])
    if not any(axis):
        axis = cross(M[0], M[2])
    trace = Fraction(N[0][0] + N[1][1] + N[2][2], den)
    return {"axis": axis, "cos": float((trace - 1) / 2)}
