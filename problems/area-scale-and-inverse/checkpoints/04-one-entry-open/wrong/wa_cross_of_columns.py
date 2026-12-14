# The determinant and k are right. For the vector, two columns of the singular matrix are crossed
# where two rows were needed: the result is perpendicular to the columns, so it is the transpose
# of H that sends it to zero, not H.
from fractions import Fraction


def cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def answer(p):
    part = p["open"]
    H, row, col = part["H"], part["row"], part["col"]
    lost = cross(H[(row + 1) % 3], H[(row + 2) % 3])
    alpha = lost[col]
    beta = sum(H[row][j] * lost[j] for j in range(3) if j != col)
    singular = Fraction(-beta, alpha)
    S = [[singular if (i, j) == (row, col) else Fraction(H[i][j]) for j in range(3)] for i in range(3)]
    columns = [list(c) for c in zip(*S)]
    return {"det": alpha * part["k0"] + beta, "k": float(singular),
            "v": [float(x) for x in cross(columns[0], columns[1])]}
