"""The mix of the test of A for both programs: the same weights, but not those of the office."""


def over(shares, hand):
    return ((1 - hand) * shares[0] + hand * shares[1]) / 100


def answer(p):
    return {"fair": [over(p[k], p["a_hand"] / 100) for k in "AB"]}
