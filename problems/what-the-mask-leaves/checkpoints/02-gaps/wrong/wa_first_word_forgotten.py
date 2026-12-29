"""Only the places where a hidden word follows a seen one: a gap at the beginning is missed."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": (n - 1) * c * (1 - c)}
