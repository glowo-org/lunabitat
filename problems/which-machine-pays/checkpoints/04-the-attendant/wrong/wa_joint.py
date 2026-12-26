"""Never divides by the probability of what was seen: "the prize is in the first and he opens the third"."""


def answer(p):
    return {"knows": p["prize"][0] / 200, "blind": p["prize"][0] / 200}
