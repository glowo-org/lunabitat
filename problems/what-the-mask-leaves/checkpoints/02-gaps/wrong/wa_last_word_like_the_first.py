"""The last word, too, begins a gap whenever it is hidden."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": 2 * c + (n - 2) * c * (1 - c)}
