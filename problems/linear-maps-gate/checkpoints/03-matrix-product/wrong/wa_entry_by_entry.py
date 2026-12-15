"""The two matrices multiplied entry by entry, b_ij a_ij, the way they are added: not a product of
matrices at all."""
import math


def steps(p):
    """A and B as the page shows them; an entry of B is kept as [x, y, d] for (x + y sqrt(3)) / d."""
    B = [[(x + y * math.sqrt(3)) / d for x, y, d in row] for row in p["B_parts"]]
    return p["A"], B


def answer(p):
    A, B = steps(p)
    return {"M": [[B[i][j] * A[i][j] for j in range(2)] for i in range(2)]}
