"""Takes the slope of q ab as q: forgets that the other grey is a number in front."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [2 * p * a + q, 2 * r * b + q]}
