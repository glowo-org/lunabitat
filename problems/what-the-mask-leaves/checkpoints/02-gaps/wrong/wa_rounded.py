"""The right average, rounded to a whole number."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": round(c + (n - 1) * c * (1 - c))}
