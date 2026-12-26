"""Never divides by the probability of what was seen: "better and paid", "paid and paid again"."""


def answer(p):
    a, b = p["better"], p["worse"]
    return {"good": 0.5 * a, "again": 0.5 * a * a + 0.5 * b * b}
