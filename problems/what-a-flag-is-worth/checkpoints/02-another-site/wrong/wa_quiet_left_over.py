"""Takes what `worth` leaves to 1 for `quiet`: the real photos among the flagged ones."""


def answer(p):
    s, h, a = p["common"], p["hit"], p["mistaken"]
    worth = s * h / (s * h + (100 - s) * a)
    return {"worth": worth, "quiet": 1000 * (1 - worth)}
