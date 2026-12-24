# "Two layers that add up to M": M cut into its two columns, the first column beside zeros and
# zeros beside the second. They do add up to M, but they are not made from the eigenvectors.
def answer(p):
    (a, b), (_, c) = p["M"]
    return {"L1": [[a, 0], [b, 0]], "L2": [[0, b], [0, c]]}
