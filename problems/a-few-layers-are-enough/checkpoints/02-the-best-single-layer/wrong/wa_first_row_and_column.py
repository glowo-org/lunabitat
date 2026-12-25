# The method of checkpoint 1 on a patch that is not one layer: the first column times the first
# row, over the corner pixel. It is a layer, with the right first row and column, but not the
# closest one. Its squared distance and its share are worked out honestly, pixel by pixel.


def answer(p):
    A = p["photo"]["A"]
    B = [[A[i][0] * A[0][j] / A[0][0] for j in range(3)] for i in range(2)]
    err2 = sum((A[i][j] - B[i][j]) ** 2 for i in range(2) for j in range(3))
    total = sum(v * v for r in A for v in r)
    return {"A1": B, "err2": err2, "kept": sum(v * v for r in B for v in r) / total}
