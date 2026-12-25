# s is the mean distance |x_i - t|, not the root of the mean square: the first column then is not as
# long as the column of ones, and kappa is not 1. Point normalisation is sometimes written so.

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
    d = _offsets(p)
    s = sum(abs(x) for x in d) / 3
    return {"k_raw": _kappa(p["xs"]), "k_centred": _kappa(d), "xn": [x / s for x in d]}
