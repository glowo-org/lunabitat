"""The two factors the other way round, A B: the pipeline that does B first. Where the page says
"first A, then B", or gives the two lines mid = A @ x and out = B @ mid, that is the product
written in the order in which the steps are named. Where it gives out = B @ (A @ x), it is the
factors swapped by rote ("the order always has to be reversed")."""
import math


def steps(p):
    """A and B as the page shows them; an entry of B is kept as [x, y, d] for (x + y sqrt(3)) / d."""
    B = [[(x + y * math.sqrt(3)) / d for x, y, d in row] for row in p["B_parts"]]
    return p["A"], B


def product(X, Y):
    """Entry (i, j) is row i of X dotted with column j of Y."""
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*Y)] for row in X]


def answer(p):
    A, B = steps(p)
    return {"M": product(A, B)}
