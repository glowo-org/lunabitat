"""B at the office, but A still with the number of its test."""


def over(shares, hand):
    return ((1 - hand) * shares[0] + hand * shares[1]) / 100


def answer(p):
    printed, hand = p["office"]
    return {"fair": [over(p["A"], p["a_hand"] / 100), over(p["B"], hand / (printed + hand))]}
