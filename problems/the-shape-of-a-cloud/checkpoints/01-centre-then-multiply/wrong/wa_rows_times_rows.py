# The other product: X X^T / N, in which the rows of X meet the rows. It compares the points with
# each other and has N rows and N columns, not 2.
def answer(p):
    P = p["P"]
    n = len(P)
    mean = [sum(r[k] for r in P) / n for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    C = [[(q[0] * r[0] + q[1] * r[1]) / n for r in X] for q in X]
    return {"mean": mean, "C": C}
