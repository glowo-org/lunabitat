"""The weight of the printed pages on handwriting, and the other way round."""


def over(shares, hand):
    return ((1 - hand) * shares[0] + hand * shares[1]) / 100


def answer(p):
    printed, hand = p["office"]
    return {"fair": [over(p[k], printed / (printed + hand)) for k in "AB"]}
