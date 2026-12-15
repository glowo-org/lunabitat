# The long way, one step short: A and B recovered from their transposes and multiplied, but the
# result is not transposed back. The answer is AB, not (AB)^T.
def answer(p):
    A = [list(column) for column in zip(*p["At"])]
    B = [list(column) for column in zip(*p["Bt"])]
    return {"C": [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]}
