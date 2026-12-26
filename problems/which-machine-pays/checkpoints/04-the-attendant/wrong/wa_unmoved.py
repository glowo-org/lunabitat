"""An open machine that is not mine says nothing about mine: the share of the evenings stays, with both attendants."""


def answer(p):
    return {"knows": p["prize"][0] / 100, "blind": p["prize"][0] / 100}
