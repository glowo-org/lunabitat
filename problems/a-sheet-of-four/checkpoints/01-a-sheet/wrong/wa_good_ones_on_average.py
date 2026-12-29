"""The number of good pictures that a sheet has on average."""


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": 4 * c}
