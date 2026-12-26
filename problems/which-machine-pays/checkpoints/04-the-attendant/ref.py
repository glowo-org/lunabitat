def answer(p):
    first, second, _ = (v / 100 for v in p["prize"])    # the third one is open and empty
    fits = lambda if_second: first / 2 / (first / 2 + second * if_second)
    return {"knows": fits(1), "blind": fits(1 / 2)}     # one who knows has no choice when the prize is in the second
