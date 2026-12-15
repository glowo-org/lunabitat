def product(X, Y):
    """Entry (i, j) is row i of X dotted with column j of Y."""
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*Y)] for row in X]


def answer(p):
    """The motion that acts first stands on the right: M = (last) (first), whether the page says
    "first F, then L" or `Y = F @ X`, `Z = L @ Y`. Its blocks are the top left 3x3 and the top of
    the last column (they come out as R_L R_F and R_L t_F + t_L)."""
    chain = p["chain"]
    first, last = chain[chain["first3"]], chain[chain["last3"]]
    M = product(last, first)
    return {"R": [row[:3] for row in M[:3]], "t": [row[3] for row in M[:3]]}
