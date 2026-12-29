"""Right weights, but the pieces that are left between the gaps."""


def answer(p):
    light, heavy = sorted((p["chance"] / 100, p["other"] / 100))
    n, share = p["words"], p["light_share"] / 100
    pieces = lambda c: (1 - c) + (n - 1) * c * (1 - c)
    return {"all_texts": share * pieces(light) + (1 - share) * pieces(heavy)}
