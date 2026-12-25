# The variances are read off the diagonal of C: the larger of the variance of x and the variance
# of y is taken for the largest variance of the cloud, with that axis as its direction.
import math


def answer(p):
    (a, b), (_, c) = p["C"]
    big, small = max(a, c), min(a, c)
    return {"lams": [big, small], "axis": [1, 0] if a > c else [0, 1], "half": [math.sqrt(big), math.sqrt(small)]}
