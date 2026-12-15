# The determinant and k are right. The vector is the cross product of two rows, one of them the
# row of k, but with the value k has at the moment and not the singular one: it is perpendicular
# to a row that the singular matrix does not have.
from fractions import Fraction


def cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def answer(p):
    part = p["open"]
    H, row, col, k0 = part["H"], part["row"], part["col"], part["k0"]
    lost = cross(H[(row + 1) % 3], H[(row + 2) % 3])
    alpha = lost[col]
    beta = sum(H[row][j] * lost[j] for j in range(3) if j != col)
    estimate = [[k0 if (i, j) == (row, col) else H[i][j] for j in range(3)] for i in range(3)]
    return {"det": alpha * k0 + beta, "k": float(Fraction(-beta, alpha)),
            "v": cross(estimate[row], estimate[(row + 1) % 3])}
