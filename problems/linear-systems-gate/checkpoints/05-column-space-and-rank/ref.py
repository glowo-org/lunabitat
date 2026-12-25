from fractions import Fraction


def eliminate(rows, sides=()):
    """Row operations on a matrix until it is in echelon form: column by column from the left, the
    first entry that is not zero, at or below the current row, is exchanged up and clears what is
    under it. A column without such an entry gets no pivot. `sides` are right-hand sides: they take
    every operation with the matrix. Returns the matrix, the pivot columns and the right-hand sides."""
    U = [[Fraction(v) for v in row] for row in rows]
    Z = [[Fraction(v) for v in side] for side in sides]
    m, n = len(U), len(U[0])
    pivots = []
    for c in range(n):
        r = len(pivots)
        if r == m:
            break
        i = next((i for i in range(r, m) if U[i][c] != 0), None)
        if i is None:
            continue
        U[r], U[i] = U[i], U[r]
        for z in Z:
            z[r], z[i] = z[i], z[r]
        for i in range(r + 1, m):
            f = U[i][c] / U[r][c]
            U[i] = [x - f * y for x, y in zip(U[i], U[r])]
            for z in Z:
                z[i] -= f * z[r]
        pivots.append(c)
    return U, pivots, Z


def column_space(rows):
    """A basis of the column space: the columns of the matrix itself in which elimination finds a
    pivot. Their number is the rank."""
    _, pivots, _ = eliminate(rows)
    return [[Fraction(row[c]) for row in rows] for c in pivots]


def reached_for(rows, rhs):
    """The value of the open entry "k" of a right-hand side for which the matrix reaches it. The
    right-hand side is fixed + k * unit; both parts go through the elimination. A row of the matrix
    that ends as zeros then reads 0 = fixed_i + k * unit_i, and the system has a solution exactly
    when every such row holds."""
    j = rhs.index("k")
    fixed = [0 if v == "k" else v for v in rhs]
    unit = [int(i == j) for i in range(len(rhs))]
    _, pivots, (fixed, unit) = eliminate(rows, (fixed, unit))
    values = {-fixed[i] / unit[i] for i in range(len(pivots), len(rows)) if unit[i] != 0}
    assert len(values) == 1, "the matrix reaches this right-hand side for no k, for several, or for all"
    return values.pop()


def answer(p):
    """`third.matrix` is K, with the rows (x_i, y_i, 1) of three source points on one line, or a flat
    estimate with the row (0, 0, 1) under it; `third.rhs` is the right-hand side, its open entry
    the string "k". Both cases are the same two questions about a matrix of rank 2."""
    third = p["third"]
    basis = column_space(third["matrix"])
    k = reached_for(third["matrix"], third["rhs"])
    return {"reach": [[float(v) for v in vec] for vec in basis], "k": float(k)}
