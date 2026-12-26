"""The famous argument: one who knows can always open an empty machine, so mine stays as it was. This is right only
when the other two are equally likely. `blind` is right."""


def answer(p):
    first, second, _ = p["prize"]
    return {"knows": first / 100, "blind": first / (first + second)}
