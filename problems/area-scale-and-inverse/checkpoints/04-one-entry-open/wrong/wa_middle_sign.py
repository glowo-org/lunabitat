# Every cross product is computed with the classic slip: its middle entry as a1 b3 - a3 b1, without
# the minus sign. The determinant, row 1 . (row 2 x row 3), is then another line in k, with another
# value at the moment and another zero; and the "lost" vector, row 1 x row 2 at that zero, is not
# perpendicular to the rows.
from fractions import Fraction


def cross_slip(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[0] * c[2] - b[2] * c[0], b[0] * c[1] - b[1] * c[0]]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def answer(p):
    part = p["open"]
    H, row, col, k0 = part["H"], part["row"], part["col"], part["k0"]

    def matrix(k):
        return [[Fraction(k) if (i, j) == (row, col) else Fraction(H[i][j]) for j in range(3)] for i in range(3)]

    def det(k):
        M = matrix(k)
        return dot(M[0], cross_slip(M[1], M[2]))

    beta, alpha = det(0), det(1) - det(0)  # the slipped determinant is alpha k + beta
    singular = -beta / alpha
    S = matrix(singular)
    return {"det": float(det(k0)), "k": float(singular), "v": [float(x) for x in cross_slip(S[0], S[1])]}
