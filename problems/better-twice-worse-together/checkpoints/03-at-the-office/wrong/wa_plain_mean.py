"""Both kinds count the same, as if half of the pages were handwritten."""


def answer(p):
    return {"fair": [(s1 + s2) / 200 for s1, s2 in (p["A"], p["B"])]}
