# The habit of np.cov: X^T X is divided by N - 1 and not by N.
def answer(p):
    P = p["P"]
    n = len(P)
    mean = [sum(r[k] for r in P) / n for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    C = [[sum(r[i] * r[j] for r in X) / (n - 1) for j in (0, 1)] for i in (0, 1)]
    return {"mean": mean, "C": C}
