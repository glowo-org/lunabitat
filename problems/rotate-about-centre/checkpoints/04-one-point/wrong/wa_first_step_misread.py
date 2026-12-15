# The end is right (the product worked out and applied to the point), but the place in between is
# taken from the wrong motion: the factor on the left, which acts last, applied to X on its own.
def move(M, X):
    v = [*X, 1]
    return [sum(a * b for a, b in zip(row, v)) for row in M[:3]]


def answer(p):
    chain = p["chain"]
    first, last = chain[chain["first4"]], chain[chain["last4"]]
    return {"mid": move(last, chain["X"]), "end": move(last, move(first, chain["X"]))}
