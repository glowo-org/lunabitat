""""The transpose of a product is the product of the transposes", in the same order:
(A B)^T taken for A^T B^T. That is the transpose of B A, the table sent through first A, then B:
it is also what comes of transposing the answer of checkpoint 3."""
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
    return {"W": product(transpose(A), transpose(B))}
