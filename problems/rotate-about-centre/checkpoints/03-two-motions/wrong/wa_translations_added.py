# "Two shifts add up": the rotation block is right, R_L R_F, but the translation is t_F + t_L.
# The first translation is not turned by the rotation that acts after it.
def blocks(M):
    return [row[:3] for row in M[:3]], [row[3] for row in M[:3]]


def answer(p):
    chain = p["chain"]
    (R_first, t_first), (R_last, t_last) = blocks(chain[chain["first3"]]), blocks(chain[chain["last3"]])
    R = [[sum(R_last[i][k] * R_first[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    return {"R": R, "t": [t_first[i] + t_last[i] for i in range(3)]}
