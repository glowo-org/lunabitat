"""The first word, and then all of the words once more; also what comes out if every mask hides exactly the average number of words."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": c + n * c * (1 - c)}
