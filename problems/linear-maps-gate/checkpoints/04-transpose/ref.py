"""First B, then A sends p to A B p. Row i of the new table is that point lying on its side:
(A B p_i)^T = p_i^T B^T A^T. So the table is multiplied on the right by B^T, then by A^T:
W = B^T A^T, the transpose of A B."""
import math


def steps(p):
    """A and B as the page shows them; an entry of B is kept as [x, y, d] for (x + y sqrt(3)) / d."""
    B = [[(x + y * math.sqrt(3)) / d for x, y, d in row] for row in p["B_parts"]]
    return p["A"], B


def product(X, Y):
    """Entry (i, j) is row i of X dotted with column j of Y."""
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*Y)] for row in X]


def transpose(X):
    return [list(column) for column in zip(*X)]


def answer(p):
    A, B = steps(p)
    return {"W": product(transpose(B), transpose(A))}
