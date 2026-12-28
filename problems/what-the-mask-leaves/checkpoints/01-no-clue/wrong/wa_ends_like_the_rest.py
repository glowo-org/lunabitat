"""Every word has two neighbours, also the first and the last one."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": n * c**3}
