"""Right weights, but a gap at the beginning is missed."""


def answer(p):
    light, heavy = sorted((p["chance"] / 100, p["other"] / 100))
    n, share = p["words"], p["light_share"] / 100
    gaps = lambda c: (n - 1) * c * (1 - c)
    return {"all_texts": share * gaps(light) + (1 - share) * gaps(heavy)}
