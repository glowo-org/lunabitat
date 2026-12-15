"""The right order, B A, filled in wrongly: each row of B is dotted with a row of A, not with a
column of A. That is B times the transposed A."""
import math


def steps(p):
    """A and B as the page shows them; an entry of B is kept as [x, y, d] for (x + y sqrt(3)) / d."""
    B = [[(x + y * math.sqrt(3)) / d for x, y, d in row] for row in p["B_parts"]]
    return p["A"], B


def answer(p):
    A, B = steps(p)
    return {"M": [[sum(b * a for b, a in zip(B[i], A[j])) for j in range(2)] for i in range(2)]}
