# The rotation block is right, R_L R_F, but the wrong translation is turned by the wrong rotation:
# R_F t_L + t_F where R_L t_F + t_L is meant. (It is the translation of the chain in the other
# order.)
def blocks(M):
    return [row[:3] for row in M[:3]], [row[3] for row in M[:3]]


def answer(p):
    chain = p["chain"]
    (R_first, t_first), (R_last, t_last) = blocks(chain[chain["first3"]]), blocks(chain[chain["last3"]])
    R = [[sum(R_last[i][k] * R_first[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    return {"R": R, "t": [sum(R_first[i][k] * t_last[k] for k in range(3)) + t_first[i] for i in range(3)]}
