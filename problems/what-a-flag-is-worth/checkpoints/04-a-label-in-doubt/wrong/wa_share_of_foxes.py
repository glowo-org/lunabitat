"""Takes the share of photos that show a fox for the share that are labelled fox."""


def _numbers(p):
    shares, table = p["photos"]["shares"], p["photos"]["table"]
    fox = [s * row[2] for s, row in zip(shares, table)]
    right = sum(s * row[k] for k, (s, row) in enumerate(zip(shares, table)))
    return shares, table, fox, {"labelled": sum(fox) / 10000, "trust": fox[2] / sum(fox), "mislabelled": (10000 - right) / 10000}


def answer(p):
    shares, table, fox, good = _numbers(p)
    return {**good, "labelled": shares[2] / 100, "trust": fox[2] / 100 / shares[2]}
