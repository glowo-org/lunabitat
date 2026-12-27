"""The two overall shares of the report."""


def over(shares, hand):
    return ((1 - hand) * shares[0] + hand * shares[1]) / 100


def answer(p):
    return {"fair": [over(p["A"], p["a_hand"] / 100), over(p["B"], p["b_hand"] / 100)]}
