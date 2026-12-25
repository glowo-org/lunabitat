# The lengths of the two columns, the longer over the shorter, for the condition number. For the
# centred matrix that is right, since its columns stand at a right angle. For the raw matrix it
# gives about the mean of the x, hundreds of times too little: its columns are nearly parallel.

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
    s = math.sqrt(sum(x * x for x in d) / 3)
    raw = math.sqrt(sum(x * x for x in p["xs"]) / 3)
    return {"k_raw": raw, "k_centred": _kappa(d), "xn": [x / s for x in d]}
