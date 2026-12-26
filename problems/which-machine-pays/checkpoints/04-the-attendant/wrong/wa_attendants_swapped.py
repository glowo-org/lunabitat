"""Both numbers are right, but each stands for the other attendant."""


def answer(p):
    first, second, _ = p["prize"]
    return {"knows": first / (first + second), "blind": first / (first + 2 * second)}
