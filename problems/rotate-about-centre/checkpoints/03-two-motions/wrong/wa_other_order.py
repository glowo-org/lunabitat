# The two matrices multiplied in the order in which the steps are named: "first F, then L", or
# the lines `Y = F @ X` and `Z = L @ Y`, written as the product F L where L F is meant. Both
# blocks are those of the chain in the other order.
def product(X, Y):
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*Y)] for row in X]


def answer(p):
    chain = p["chain"]
    first, last = chain[chain["first3"]], chain[chain["last3"]]
    M = product(first, last)
    return {"R": [row[:3] for row in M[:3]], "t": [row[3] for row in M[:3]]}
