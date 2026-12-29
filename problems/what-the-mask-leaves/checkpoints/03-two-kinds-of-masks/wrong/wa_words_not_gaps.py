"""The hidden words, not the gaps."""


def answer(p):
    light, heavy = sorted((p["chance"] / 100, p["other"] / 100))
    n, share = p["words"], p["light_share"] / 100
    return {"all_texts": n * (share * light + (1 - share) * heavy)}
