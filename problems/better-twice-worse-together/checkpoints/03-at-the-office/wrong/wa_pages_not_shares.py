"""How many pages of the day are right, not which share."""


def over(shares, hand):
    return ((1 - hand) * shares[0] + hand * shares[1]) / 100


def answer(p):
    printed, hand = p["office"]
    return {"fair": [(printed + hand) * over(p[k], hand / (printed + hand)) for k in "AB"]}
