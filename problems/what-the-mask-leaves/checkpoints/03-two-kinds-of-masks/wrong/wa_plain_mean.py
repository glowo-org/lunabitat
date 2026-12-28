"""Both kinds of masks weigh the same."""


def answer(p):
    light, heavy = sorted((p["chance"] / 100, p["other"] / 100))
    n, share = p["words"], p["light_share"] / 100
    gaps = lambda c: c + (n - 1) * c * (1 - c)
    return {"all_texts": (gaps(light) + gaps(heavy)) / 2}
