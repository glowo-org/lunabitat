def transpose(X):
    return [list(column) for column in zip(*X)]


def product(X, Y):
    """Entry (i, j) is row i of X dotted with column j of Y."""
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*Y)] for row in X]


def answer(p):
    """The long way, as the definitions say it: A and B from their transposes, AB, then its
    transpose. (It equals B^T A^T, the product of the two given matrices in the other order.)"""
    A, B = transpose(p["At"]), transpose(p["Bt"])
    return {"C": transpose(product(A, B))}
