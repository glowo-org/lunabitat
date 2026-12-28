"""The first word, too, has to follow a seen one."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": n * c * (1 - c)}
