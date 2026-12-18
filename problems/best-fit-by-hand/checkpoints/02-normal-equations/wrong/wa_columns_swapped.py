# The columns of A in the order (1, x), as if the unknowns were (q, m): both answers come out
# turned round.
def answer(p):
    A = [[1, x] for x in p["xs"]]
    b = p["ys"]
    N = [[sum(row[i] * row[j] for row in A) for j in range(2)] for i in range(2)]
    r = [sum(row[i] * y for row, y in zip(A, b)) for i in range(2)]
    return {"N": N, "r": r}
