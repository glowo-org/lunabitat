def move(M, X):
    """A rigid motion [R t; 0 1] applied to the point X: the 4x4 matrix times (x, y, z, 1),
    without the 1 at the end."""
    v = [*X, 1]
    return [sum(a * b for a, b in zip(row, v)) for row in M[:3]]


def answer(p):
    """In the product M = L F (`M = L @ F`) the factor on the right, next to the point, acts first.
    The point goes through F, and what comes out goes through L: M X = L (F X)."""
    chain = p["chain"]
    first, last = chain[chain["first4"]], chain[chain["last4"]]
    mid = move(first, chain["X"])
    return {"mid": mid, "end": move(last, mid)}
