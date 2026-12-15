from fractions import Fraction


def cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def answer(p):
    """det H is the triple product of the rows of H. Take the two rows without k as the base of
    the box: their cross product `lost` holds no k, and the row of k dotted with it is a line in k,
    alpha k + beta. It is zero at k = -beta / alpha, and there `lost` is perpendicular to all three
    rows, so H sends it to zero."""
    part = p["open"]
    H, row, col = part["H"], part["row"], part["col"]
    lost = cross(H[(row + 1) % 3], H[(row + 2) % 3])  # row i . (row i+1 x row i+2) is det H for every i
    alpha = lost[col]
    beta = sum(H[row][j] * lost[j] for j in range(3) if j != col)
    singular = Fraction(-beta, alpha)
    return {"det": alpha * part["k0"] + beta, "k": float(singular), "v": lost}
