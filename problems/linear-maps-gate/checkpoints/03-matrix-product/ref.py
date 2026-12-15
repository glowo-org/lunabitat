"""The pipeline sends x to B (A x), whichever way the page tells it: the step that acts first stands
next to the point. B (A x) = (B A) x, so the single matrix is the product B A."""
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
    return {"M": product(B, A)}
