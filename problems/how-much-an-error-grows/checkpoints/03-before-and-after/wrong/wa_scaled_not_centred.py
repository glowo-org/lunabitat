# The columns are scaled but not centred: every x is divided by the size of the raw x (their root
# mean square). Both columns then have the same length, but they are as nearly parallel as before,
# and kappa is still in the hundreds.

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
    rms = math.sqrt(sum(x * x for x in p["xs"]) / 3)
    return {"k_raw": _kappa(p["xs"]), "k_centred": _kappa(d), "xn": [x / rms for x in p["xs"]]}
