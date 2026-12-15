# The rule for two rows and two columns stretched to three: the product of the main diagonal minus
# the product of the other diagonal, for the determinant at the value k has now. (The other two
# fields are kept right, so that this file fails for the determinant alone.)
from fractions import Fraction


def cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def answer(p):
    part = p["open"]
    H, row, col, k0 = part["H"], part["row"], part["col"], part["k0"]
    lost = cross(H[(row + 1) % 3], H[(row + 2) % 3])
    alpha = lost[col]
    beta = sum(H[row][j] * lost[j] for j in range(3) if j != col)
    E = [[k0 if (i, j) == (row, col) else H[i][j] for j in range(3)] for i in range(3)]
    return {"det": E[0][0] * E[1][1] * E[2][2] - E[0][2] * E[1][1] * E[2][0],
            "k": float(Fraction(-beta, alpha)), "v": lost}
