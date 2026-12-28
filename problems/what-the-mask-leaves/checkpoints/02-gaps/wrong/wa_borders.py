"""Every place where a hidden and a seen word meet."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": 2 * (n - 1) * c * (1 - c)}
