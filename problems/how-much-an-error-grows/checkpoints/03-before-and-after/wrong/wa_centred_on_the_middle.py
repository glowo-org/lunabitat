# The middle one of the three x is subtracted, not the mean. The columns of the matrix do not come to stand at
# a right angle, and the scale is taken from offsets that do not sum to 0.

import math


def _kappa(first):
    """The condition number of the matrix with the rows (first_i, 1): sigma_1 / sigma_2, from the
    eigenvalues of A^T A = [[sum of squares, sum], [sum, 3]]. The small eigenvalue is the determinant
    over the large one: the usual formula would lose it in the subtraction."""
    trace = sum(x * x for x in first) + len(first)
    det = len(first) * sum(x * x for x in first) - sum(first) ** 2
    large = (trace + math.sqrt(trace * trace - 4 * det)) / 2
    return large / math.sqrt(det)


def _offsets(p):
    mean = sum(p["xs"]) / 3
    return [x - mean for x in p["xs"]]



def answer(p):
    middle = sorted(p["xs"])[1]
    e = [x - middle for x in p["xs"]]
    s = math.sqrt(sum(x * x for x in e) / 3)
    return {"k_raw": _kappa(p["xs"]), "k_centred": _kappa(e), "xn": [x / s for x in e]}
