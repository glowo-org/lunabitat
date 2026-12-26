"""`knows` is right. One who does not know tells me nothing, so the share of the evenings stays: this forgets to throw
away the evenings on which he opens the machine with the prize."""


def answer(p):
    first, second, _ = p["prize"]
    return {"knows": first / (first + 2 * second), "blind": first / 100}
