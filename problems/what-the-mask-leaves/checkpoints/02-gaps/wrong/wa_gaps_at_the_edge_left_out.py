"""Only the gaps with a seen word on both sides."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": (n - 1) * c * (1 - c) - c + c**n}
