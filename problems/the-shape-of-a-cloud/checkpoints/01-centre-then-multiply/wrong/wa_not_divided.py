# X^T X itself is given: the division by N is forgotten.
def answer(p):
    P = p["P"]
    n = len(P)
    mean = [sum(r[k] for r in P) / n for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    C = [[sum(r[i] * r[j] for r in X) for j in (0, 1)] for i in (0, 1)]
    return {"mean": mean, "C": C}
