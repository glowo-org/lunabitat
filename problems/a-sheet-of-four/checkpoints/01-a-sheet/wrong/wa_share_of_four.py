"""The share of good pictures on such a sheet, not how likely the sheet is."""


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": k / 4}
