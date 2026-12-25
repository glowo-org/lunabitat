# The mean is right, but it is not subtracted: C is taken from the raw table, P^T P / N, which
# is C plus mean mean^T.
def answer(p):
    P = p["P"]
    n = len(P)
    mean = [sum(r[k] for r in P) / n for k in (0, 1)]
    C = [[sum(r[i] * r[j] for r in P) / n for j in (0, 1)] for i in (0, 1)]
    return {"mean": mean, "C": C}
