"""Stops at the product: a fox and labelled fox, as a share of all photos, not of the fox labels."""


def _numbers(p):
    shares, table = p["photos"]["shares"], p["photos"]["table"]
    fox = [s * row[2] for s, row in zip(shares, table)]
    right = sum(s * row[k] for k, (s, row) in enumerate(zip(shares, table)))
    return shares, table, fox, {"labelled": sum(fox) / 10000, "trust": fox[2] / sum(fox), "mislabelled": (10000 - right) / 10000}


def answer(p):
    shares, table, fox, good = _numbers(p)
    return {**good, "trust": fox[2] / 10000}
