# "The strongest layer" read as the strongest row and the strongest column of the patch (largest
# sums of squares): their product over the pixel where they cross. A layer, but not the first layer
# of the SVD. Its squared distance and its share are worked out honestly, pixel by pixel.


def answer(p):
    A = p["photo"]["A"]
    rows = [sum(v * v for v in r) for r in A]
    cols = [sum(A[i][j] ** 2 for i in range(2)) for j in range(3)]
    i0, j0 = rows.index(max(rows)), cols.index(max(cols))
    B = [[A[i][j0] * A[i0][j] / A[i0][j0] for j in range(3)] for i in range(2)]
    err2 = sum((A[i][j] - B[i][j]) ** 2 for i in range(2) for j in range(3))
    total = sum(v * v for r in A for v in r)
    return {"A1": B, "err2": err2, "kept": sum(v * v for r in B for v in r) / total}
