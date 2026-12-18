def answer(p):
    A = [[x, 1] for x in p["xs"]]  # one row per point, one column per unknown: (m, q)
    b = p["ys"]
    N = [[sum(row[i] * row[j] for row in A) for j in range(2)] for i in range(2)]
    r = [sum(row[i] * y for row, y in zip(A, b)) for i in range(2)]
    return {"N": N, "r": r}
