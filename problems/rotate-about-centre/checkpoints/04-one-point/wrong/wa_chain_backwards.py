# The product is read from left to right, like a sentence: in M = L F the point is pushed through
# L first and through F after it. Both places are those of the chain in the other order.
def move(M, X):
    v = [*X, 1]
    return [sum(a * b for a, b in zip(row, v)) for row in M[:3]]


def answer(p):
    chain = p["chain"]
    first, last = chain[chain["first4"]], chain[chain["last4"]]
    mid = move(last, chain["X"])
    return {"mid": mid, "end": move(first, mid)}
