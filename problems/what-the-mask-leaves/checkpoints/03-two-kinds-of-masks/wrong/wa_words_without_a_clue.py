"""Right weights, but the count of the first checkpoint."""


def answer(p):
    light, heavy = sorted((p["chance"] / 100, p["other"] / 100))
    n, share = p["words"], p["light_share"] / 100
    count = lambda c: 2 * c**2 + (n - 2) * c**3
    return {"all_texts": share * count(light) + (1 - share) * count(heavy)}
