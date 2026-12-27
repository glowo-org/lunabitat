"""A at the office, but B still with the number of its test."""


def over(shares, hand):
    return ((1 - hand) * shares[0] + hand * shares[1]) / 100


def answer(p):
    printed, hand = p["office"]
    return {"fair": [over(p["A"], hand / (printed + hand)), over(p["B"], p["b_hand"] / 100)]}
