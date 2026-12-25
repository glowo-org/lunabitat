# The two columns of the table are taken the other way round, y first: the mean has its entries
# swapped, and so has the diagonal of C.
def answer(p):
    P = [[r[1], r[0]] for r in p["P"]]
    n = len(P)
    mean = [sum(r[k] for r in P) / n for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    C = [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]
    return {"mean": mean, "C": C}
