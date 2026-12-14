# The order of the two motions is right, but each motion [R t; 0 1] is read as "shift by t, then
# turn": R (X + t) where R X + t is meant. That is one more order mistake, inside a single matrix:
# [R t; 0 1] is T(t) R, the rotation next to the point.
def shift_then_turn(M, X):
    shifted = [X[i] + M[i][3] for i in range(3)]
    return [sum(M[i][k] * shifted[k] for k in range(3)) for i in range(3)]


def answer(p):
    chain = p["chain"]
    first, last = chain[chain["first4"]], chain[chain["last4"]]
    mid = shift_then_turn(first, chain["X"])
    return {"mid": mid, "end": shift_then_turn(last, mid)}
