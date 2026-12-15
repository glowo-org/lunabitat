from fractions import Fraction


def rref(rows):
    """The reduced row echelon form, column by column from the left: the first entry that is not
    zero, at or below the current row, is exchanged up and scaled to 1, and clears the rest of its
    column, above and below. A column without such an entry gets no pivot."""
    R = [[Fraction(v) for v in row] for row in rows]
    m, n = len(R), len(R[0])
    r = 0
    for c in range(n):
        if r == m:
            break
        i = next((i for i in range(r, m) if R[i][c] != 0), None)
        if i is None:
            continue
        R[r], R[i] = R[i], R[r]
        R[r] = [x / R[r][c] for x in R[r]]
        for i in range(m):
            if i != r:
                f = R[i][c]
                R[i] = [x - f * y for x, y in zip(R[i], R[r])]
        r += 1
    return R


def answer(p):
    return {"R": [[float(v) for v in row] for row in rref(p["A"])]}
