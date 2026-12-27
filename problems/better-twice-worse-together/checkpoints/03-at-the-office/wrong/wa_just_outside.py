"""Both right, but 0.0003 too large: just outside what the form lets pass."""


def over(shares, hand):
    return ((1 - hand) * shares[0] + hand * shares[1]) / 100


def answer(p):
    printed, hand = p["office"]
    return {"fair": [over(p[k], hand / (printed + hand)) + 0.0003 for k in "AB"]}
