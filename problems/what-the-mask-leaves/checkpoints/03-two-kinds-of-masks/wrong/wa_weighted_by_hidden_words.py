"""The weights are shares of the hidden words, not of the texts."""


def answer(p):
    light, heavy = sorted((p["chance"] / 100, p["other"] / 100))
    n, share = p["words"], p["light_share"] / 100
    gaps = lambda c: c + (n - 1) * c * (1 - c)
    a, b = share * light, (1 - share) * heavy
    return {"all_texts": (a * gaps(light) + b * gaps(heavy)) / (a + b)}
