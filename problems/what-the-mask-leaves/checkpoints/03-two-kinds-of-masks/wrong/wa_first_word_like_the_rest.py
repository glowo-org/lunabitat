"""Right weights, but the first word has to follow a seen one."""


def answer(p):
    light, heavy = sorted((p["chance"] / 100, p["other"] / 100))
    n, share = p["words"], p["light_share"] / 100
    gaps = lambda c: n * c * (1 - c)
    return {"all_texts": share * gaps(light) + (1 - share) * gaps(heavy)}
