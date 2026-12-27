"""The weight of the rarer kind as its pages over those of the other kind, not over all pages."""


def over(shares, hand):
    return ((1 - hand) * shares[0] + hand * shares[1]) / 100


def answer(p):
    printed, hand = p["office"]
    few = min(printed, hand) / max(printed, hand)
    return {"fair": [over(p[k], few if hand < printed else 1 - few) for k in "AB"]}
