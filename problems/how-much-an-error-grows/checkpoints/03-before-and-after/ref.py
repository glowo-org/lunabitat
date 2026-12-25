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
    """Raw: the matrix with the rows (x_i, 1). Centred: the mean is taken from every x, the columns
    stand at a right angle, and kappa is the ratio of their lengths. Scaled by s with
    s^2 = sum d^2 / 3, the first column is as long as the column of ones, and kappa is 1."""
    d = _offsets(p)
    s = math.sqrt(sum(x * x for x in d) / 3)
    return {"k_raw": _kappa(p["xs"]), "k_centred": _kappa(d), "xn": [x / s for x in d]}
