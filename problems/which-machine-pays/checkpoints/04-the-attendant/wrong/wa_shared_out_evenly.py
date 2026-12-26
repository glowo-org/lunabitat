"""Gives half of the third machine's share to each of the other two."""


def answer(p):
    first, _, third = (v / 100 for v in p["prize"])
    return {"knows": first + third / 2, "blind": first + third / 2}
