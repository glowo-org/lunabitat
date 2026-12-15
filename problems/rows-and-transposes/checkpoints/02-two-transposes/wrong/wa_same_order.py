# "The transpose of a product is the product of the transposes", in the same order: A^T B^T.
# That is (BA)^T, the stored form of the map "A, then B".
def answer(p):
    At, Bt = p["At"], p["Bt"]
    return {"C": [[sum(At[i][k] * Bt[k][j] for k in range(2)) for j in range(2)] for i in range(2)]}
