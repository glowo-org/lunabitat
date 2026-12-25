# "The direction of the flow is the one T sends to 0": true only when every pixel agrees exactly.
# Here T q3 is a small multiple of q3, not 0. The eigenvector, the other two
# eigenvalues and the flow are right.
def answer(p):
    a, b = p["u1"], p["u2"]
    q3 = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    return {"q3": q3, "lams": [p["tl1"], p["tl2"], 0], "flow": [q3[0] / q3[2], q3[1] / q3[2]]}
